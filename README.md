<div align="center">

<img src="docs/media/icon_180.png" alt="The Immaculate icon" width="96">

<h1>Immaculate</h1>

**A native Mac cleaner and system monitor that never loses your data.**

It moves only what you tick to the Bin, with Put Back, and never deletes on its own.

![status: early 2027](https://img.shields.io/badge/status-early%202027-7c5cd6)
![macOS 27](https://img.shields.io/badge/macOS-27-5c6371)
![Swift 6](https://img.shields.io/badge/Swift-6-5c6371)

[Website](https://adi-debug-source.github.io/Immaculate/) · [Watch the film](https://adi-debug-source.github.io/Immaculate/#film)

</div>

<p align="center">
  <img src="docs/media/hero.webp" alt="Immaculate: tidy everything, lose nothing. The review screen, Space Lens and Monitor on a dark stage." width="100%">
</p>

Immaculate finds the junk, maps the space, uninstalls apps cleanly and watches the vitals, and never loses your data. It shows you every item, moves only what you tick to the Bin, and keeps Put Back. It never deletes on its own: only Empty Bin and thinning Time Machine snapshots are for good, and both ask first.

Not yet released: it is in daily use now and comes out in early 2027. The source is private for now.

<p align="center">
  <img src="docs/media/demo.gif" alt="Cleanup scans, the review opens, 2.4 GB moves to the Bin and Put Back brings it home; then Space Lens, Updates and the menu bar panel." width="100%">
</p>

<p align="center"><sub>A scan, the review, the move to the Bin and Put Back, then Space Lens, Updates and the menu bar. <a href="https://adi-debug-source.github.io/Immaculate/#film">Watch the film in full on the website.</a></sub></p>

## What it does

| Section | What it does |
|---|---|
| Cleanup | Caches, logs, old installers and developer clutter, grouped and sized, each with a reason. |
| Space Lens | The whole disk as rings, the known heavy places, and old project build folders. |
| Applications and Leftovers | Uninstall an app with every file it keeps in `~/Library`, and find what deleted apps left behind. |
| AI cleanup | Old Claude Code and Codex sessions, read against their own records, offered only when safe. |
| Monitor | Processor, memory pressure, heat and battery, live, with a panel in the menu bar. |
| Updates | Homebrew, the App Store, npm, uv and apps' own feeds, in one place. |
| Background items | What starts with the Mac. |
| Maintenance | Flush DNS, reindex Spotlight, thin Time Machine snapshots. |
| Protection | FileVault, Gatekeeper, SIP, the firewall and XProtect, read only. |
| Statistics | A tally of what moved, and what stayed. |

## The promise

- **It only moves.** Every item goes to the Bin. Put Back follows every move but one: an archived Claude session, which needs a confirm of its own. Only Empty Bin and thinning Time Machine snapshots are for good, and both ask first.
- **You see everything first.** A scan proposes; you review, untick anything, and press Move to Bin.
- **When it is not sure, it leaves things alone.** If it cannot tell whether an app is open or a folder is in use, the item stays where it is.
- **No telemetry, no account.** It never phones home. Only the Updates check goes online, to read apps' own update feeds.

<p align="center">
  <img src="docs/media/shots/review_2200.webp" alt="Cleanup's review: 3.3 GB and 27 items ready to move to the Bin. App caches is open, with Spotify ticked and Slack open now, so skipped." width="100%">
  <br><sub>Finds the junk, and shows its working.</sub>
</p>

<p align="center">
  <img src="docs/media/shots/lens_root_2200.webp" alt="Space Lens on Macintosh HD: 371 GB drawn as rings, with Your home, Applications, known heavy places and old project build folders." width="100%">
  <br><sub>A map of where it all went.</sub>
</p>

<p align="center">
  <img src="docs/media/shots/apps_2200.webp" alt="Applications: your largest apps, 29.9 GB with their support files. Final Cut Pro and GarageBand are ticked, and the button reads Uninstall 2." width="100%">
  <br><sub>Out goes the app, trail and all.</sub>
</p>

<p align="center">
  <img src="docs/media/shots/desk.webp" alt="Monitor on the desktop with the menu bar panel open beside it: All fine, processor 32 %, memory 44 %, 47 °C, battery 68 %." width="100%">
  <br><sub>What your Mac is up to right now.</sub>
</p>

<details>
<summary>More screens</summary>
<br>

<p align="center"><img src="docs/media/shots/putback_2200.webp" alt="After the move: 2.4 GB and 24 items moved to the Bin, with Put Back on the line under the buttons." width="100%"><br><sub>Put Back</sub></p>
<p align="center"><img src="docs/media/shots/lens_developer_2200.webp" alt="Space Lens inside Developer: 28.0 GB, with CoreSimulator and Xcode." width="100%"><br><sub>Space Lens</sub></p>
<p align="center"><img src="docs/media/shots/leftovers_2200.webp" alt="Leftovers of deleted apps: 2.4 GB from Adobe Creative Cloud, Microsoft Teams, Arc, Skype and Hidden Bar." width="100%"><br><sub>Leftovers</sub></p>
<p align="center"><img src="docs/media/shots/ai_2200.webp" alt="AI cleanup: 2.0 GB of Claude Code files, old sessions listed by project, two ticked." width="100%"><br><sub>AI cleanup</sub></p>
<p align="center"><img src="docs/media/shots/gallery_updates.webp" alt="Updates: three waiting to install, Helium, Klack and ffmpeg, ticked, with macOS 27.2.1 left to System Settings." width="100%"><br><sub>Updates</sub></p>
<p align="center"><img src="docs/media/shots/gallery_background.webp" alt="Background items: 4 of 5 on, each with its owner and a switch." width="100%"><br><sub>Background items</sub></p>
<p align="center"><img src="docs/media/shots/gallery_maintenance.webp" alt="Maintenance: Flush DNS, Reindex Spotlight and Thin Time Machine snapshots, each with a Run button." width="100%"><br><sub>Maintenance</sub></p>
<p align="center"><img src="docs/media/shots/gallery_protection.webp" alt="Protection: 4 of 5 on, read only. The firewall is the one that is off." width="100%"><br><sub>Protection</sub></p>
<p align="center"><img src="docs/media/shots/gallery_statistics.webp" alt="Statistics: 7.4 GB freed since 8 September over 8 runs, as a bar for each run." width="100%"><br><sub>Statistics</sub></p>
<p align="center"><img src="docs/media/shots/gallery_monitor.webp" alt="Monitor: All fine, with processor, memory, temperature, disk and battery." width="100%"><br><sub>Monitor</sub></p>

</details>

## For the terminal

The command line reads everything the app reads and moves nothing except Put Back. There is no Empty Bin command, so no script or agent can empty your Bin.

```text
$ immaculate help
  immaculate scan [--subsections ids] [--human]    what could be cleaned; moves nothing
  immaculate apps [--human]                        the installed apps and what each keeps; moves nothing
  immaculate leftovers [--human]                   what deleted apps left behind; moves nothing
  immaculate lens [path] [--human]                 Space Lens's map of the disk, a folder or a drive; moves nothing
  immaculate builds [--human]                      old project build folders and why others were skipped; moves nothing
  immaculate stats [--human]                       what has been freed, from the run log; changes nothing
  immaculate clean [--subsections ids] [--human]   open Immaculate's review with those items ticked
  immaculate put-back [--run id] [--human]         put a run's items back where they were

Output is JSON on stdout unless --human is given. Nothing is ever moved by
this command except Put Back: clean, uninstall, builds move and ai move only open
the app, and a person clicks Move to Bin, Uninstall or Move ticked to Bin there. An archived Claude session
has no Put Back. There is no command to empty the Bin.
```

## How it is tested and built

Every change has to pass one self-test, built round what would hurt: a file lost or put back wrongly, a wrong figure, or anything that runs or goes online without a press. It works on throwaway folders, in a sandbox with the home folder fenced off and the network denied. Swift 6 and SwiftUI, no third-party code. Fonts under the [SIL Open Font Licence](docs/fonts).

## What happens next

Now: in daily use, being refined. Early 2027: finished, and tested in full. Then: released, signed and notarised, with a Homebrew cask.

---

Made by Aditya Kumar. Questions and ideas are welcome as an issue on this repository.

Also by Aditya Kumar: [Tokenmeter](https://github.com/Adi-debug-source/tokenmeter), which shows what your AI coding would have cost at API rates, and [Bytemeter](https://github.com/Adi-debug-source/bytemeter), which counts every byte your Mac sends and receives.
