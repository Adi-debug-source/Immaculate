"""Checks the showcase: HTML parses with balanced tags, ids are unique, every
local reference exists, every media file is
used, no dash characters, no outside request but the two to GoatCounter
(its script, served from here and unchanged, sends the visit; the page reads
the total), JavaScript size.
usage: python3 tools/check_site.py ."""
import hashlib, html.parser, os, re, sys

GC_SEND = 'https://immaculate.goatcounter.com/count'
GC_READ = 'fetch("https://immaculate.goatcounter.com/counter/TOTAL.json")'
GC_SCRIPT = '792b7abd26c1fb6ae62906833e09a301251e2641816e69e4f95aba518f3fe3f0'   # gc.zgo.at/count.js, 30 November 2026

S = sys.argv[1]
DOCS = os.path.join(S, 'docs')
page = open(os.path.join(DOCS, 'index.html'), encoding='utf-8').read()
readme = open(os.path.join(S, 'README.md'), encoding='utf-8').read()
problems = []

VOID = {'meta', 'link', 'img', 'source', 'br', 'input', 'hr', 'wbr', 'area', 'base', 'col', 'embed', 'track'}
class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.ids = []; self.refs = []; self.scripts = []; self.in_script = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID: self.stack.append((tag, self.getpos()))
        if 'id' in a: self.ids.append(a['id'])
        for k in ('src', 'href', 'poster'):
            if a.get(k): self.refs.append(a[k])
        if a.get('srcset'):
            self.refs += [part.strip().split()[0] for part in a['srcset'].split(',')]
        if tag == 'img' and 'alt' not in a: problems.append('img without alt at %s' % (self.getpos(),))
        if tag == 'script': self.in_script = True
    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack or self.stack[-1][0] != tag:
            problems.append('mismatched </%s> at %s, open: %s' % (tag, self.getpos(), self.stack[-1] if self.stack else None)); return
        self.stack.pop()
        if tag == 'script': self.in_script = False
    def handle_data(self, data):
        if self.in_script: self.scripts.append(data)
p = P(); p.feed(page); p.close()
if p.stack: problems.append('unclosed: %s' % p.stack)
dupes = {i for i in p.ids if p.ids.count(i) > 1}
if dupes: problems.append('duplicate ids: %s' % dupes)
for href in re.findall(r'href="#([^"]+)"', page):
    if href not in p.ids: problems.append('anchor #%s has no target' % href)
for href in re.findall(r'https://adi-debug-source\.github\.io/Immaculate/#([^")\s]+)', readme):
    if href not in p.ids: problems.append('README links to #%s, which the page lacks' % href)
for ref in re.findall(r'(?:aria-controls|aria-labelledby|data-for)="([^"]+)"', page):
    if ref not in p.ids: problems.append('id reference %s has no target' % ref)

used = set()
for r in p.refs:
    if r.startswith(('http://', 'https://', '#', 'mailto:')) or r.startswith('data:'): continue
    used.add(os.path.normpath(r))
# the fonts the stylesheet names
used |= {os.path.normpath(u) for u in re.findall(r'url\("([^"]+)"\)', page)}
# files the script builds at run time, named as its file() and fitting() name them:
# a stage's picture is <stem> in Lavender and <stem>_<shade> in the other accents,
# at 2200 and phone; the main screen and The Sensible One are accent_<shade>;
# any other font is font_<font>, at 1440 and phone.
def worn(stem, shade): return stem if shade == 'lavender' else '%s_%s' % (stem, shade)
built = set()
for shade in re.findall(r'data-shade="([a-z]+)"', page):
    for stem in set(re.findall(r'data-f="([a-z0-9_]+)"', page)):
        name = 'accent_' + shade if stem == 'main' else worn(stem, shade)
        built |= {'media/shots/%s_%s.webp' % (name, w) for w in ('2200', 'phone')}
    for font in re.findall(r'data-font="([a-z]+)"', page):
        name = 'accent_' + shade if font == 'sensible' else worn('font_' + font, shade)
        built |= {'media/shots/%s_%s.webp' % (name, w) for w in ('1440', 'phone')}
print('names the script can build', len(built))
used |= built
used |= {os.path.normpath(u) for u in re.findall(r'https://adi-debug-source\.github\.io/Immaculate/([^"#]+)', page)}
for r in re.findall(r'(?:src|href)="(docs/[^"#]+)"|\]\((docs/[^)#]+)\)', readme):
    r = r[0] or r[1]
    used.add(os.path.normpath(r[len('docs/'):]))
for u in sorted(used):
    if not os.path.exists(os.path.join(DOCS, u)): problems.append('missing: ' + u)
for base, _, files in os.walk(os.path.join(DOCS, 'media')):
    for f in files:
        rel = os.path.relpath(os.path.join(base, f), DOCS)
        if rel not in used and not f.startswith('.'): problems.append('unused media: ' + rel)

for name, text in (('index.html', page), ('README.md', readme)):
    for ch in '\u2013\u2014':
        if ch in text: problems.append('%s has U+%04X' % (name, ord(ch)))
    # The page may say there is no download; it may not offer one.
    for said in ('Can I download it yet?', 'There is no download yet.'): text = text.replace(said, '')
    for word in re.findall(r'\b(download|install now|get it|buy|price|free trial)\b', text, re.I):
        problems.append('%s says %r' % (name, word))
# outside requests: only <a href> and the three meta tags may hold an absolute URL,
# and the one script tag that tells GoatCounter's script where to send the visit
for m in re.finditer(r'(\w[\w:-]*)="(https?://[^"]+)"', page):
    attr = m.group(1)
    if attr == 'data-goatcounter' and m.group(2) == GC_SEND and page.count('data-goatcounter=') == 1: continue
    line = page[:m.start()].count('\n') + 1
    before = page[page.rfind('<', 0, m.start()):m.start()]
    if not (before.startswith('<a ') and attr == 'href') and not (before.startswith('<meta') and attr == 'content'):
        problems.append('absolute URL that could load: line %d %s' % (line, attr))
if re.search(r'url\(\s*["\']?https?:', page): problems.append('CSS url() to an outside address')
inline = ''.join(p.scripts)
if inline.count(GC_READ) > 1: problems.append('the total is read more than once')
if re.search(r'\bfetch\(|XMLHttpRequest|import\(|new Image\(|sendBeacon|https?://', inline.replace(GC_READ, '')): problems.append('script makes a request')
if GC_READ in inline and 'if (!skip) ' + GC_READ not in inline: problems.append('the total is read for a visitor who asked not to be counted')
if 'toggle-goatcounter' in page: problems.append("the page links to #toggle-goatcounter, which makes GoatCounter's script show an alert")
if 'src="count.js"' in page:
    if hashlib.sha256(open(os.path.join(DOCS, 'count.js'), 'rb').read()).hexdigest() != GC_SCRIPT: problems.append("count.js is not GoatCounter's script as pinned")
    # Counting needs its plain words and its way out beside it.
    for need in ('by GoatCounter with no cookies and no IP addresses kept', '<button class="out" type="button">', 'localStorage.setItem("skipgc", "t")'):
        if need not in page: problems.append('visits are counted but the page lacks %r' % need)
elif GC_SEND in page or GC_READ in page: problems.append('GoatCounter is named but its script is not loaded')
js = ''.join(p.scripts).encode()
print('script bytes', len(js))
print('ids', len(p.ids), 'refs', len(used))
print('\n'.join(problems) if problems else 'no problems')
