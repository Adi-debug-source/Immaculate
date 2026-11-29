"""Checks the showcase: HTML parses with balanced tags, ids are unique, every
local reference exists, every media file is
used, no dash characters, no outside request, JavaScript size.
usage: python3 tools/check_site.py ."""
import html.parser, os, re, sys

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
for ref in re.findall(r'(?:aria-controls|aria-labelledby|data-for)="([^"]+)"', page):
    if ref not in p.ids: problems.append('id reference %s has no target' % ref)

used = set()
for r in p.refs:
    if r.startswith(('http://', 'https://', '#', 'mailto:')) or r.startswith('data:'): continue
    used.add(os.path.normpath(r))
# files the script builds at run time: media/shots/accent_<shade> and font_<font>
for shade in re.findall(r'data-shade="([a-z]+)"', page):
    used |= {'media/shots/accent_%s_%s.webp' % (shade, w) for w in ('1100', '1440', '2200', 'phone')}
for font in re.findall(r'data-font="([a-z]+)"', page):
    if font != 'sensible': used |= {'media/shots/font_%s_%s.webp' % (font, w) for w in ('1100', '1440', '2200', 'phone')}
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
    for word in re.findall(r'\b(download|install now|get it|buy|price|free trial)\b', text, re.I):
        problems.append('%s says %r' % (name, word))
# outside requests: only <a href> and the three meta tags may hold an absolute URL
for m in re.finditer(r'(\w[\w:-]*)="(https?://[^"]+)"', page):
    attr = m.group(1)
    line = page[:m.start()].count('\n') + 1
    before = page[page.rfind('<', 0, m.start()):m.start()]
    if not (before.startswith('<a ') and attr == 'href') and not (before.startswith('<meta') and attr == 'content'):
        problems.append('absolute URL that could load: line %d %s' % (line, attr))
if re.search(r'url\(\s*["\']?https?:', page): problems.append('CSS url() to an outside address')
if re.search(r'\bfetch\(|XMLHttpRequest|import\(|new Image\(', ''.join(p.scripts)): problems.append('script makes a request')
js = ''.join(p.scripts).encode()
print('script bytes', len(js))
print('ids', len(p.ids), 'refs', len(used))
print('\n'.join(problems) if problems else 'no problems')
