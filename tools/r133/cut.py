#!/usr/bin/env python3
"""r133: file Entreprises Fictives' Rust-port parts (census in census.md beside this; Social Engineering's
tools/r257/cut.py the model). Prints each part's ref; --dry prints the plan."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DRY = "--dry" in sys.argv
BASE = "4dbd871"
LINES = {}
for f in open(os.path.join(HERE, "live.txt")).read().split():
    LINES[f] = subprocess.run(["git", "show", BASE + ":" + f], cwd=ROOT, capture_output=True, text=True).stdout.count("\n")
def T(*n): return ["tests/%s.py" % x for x in n]
def O(*n): return ["tools/%s.py" % x for x in n]
COMMON = """READ FIRST: ~/Documents/GitHub/ficelle/docs/rust-port.md (strangler; parity on real pages before a switch; the tests as the spec; the switch, each file's shim, is the part's LAST commit, so a session cut off midway leaves the Python serving) and its "A visuel's own crate" section (ficelle r2131), then this repo's foundation part (r133's part F) for where the crate lives and how a tools/<x>.py or tests/<x>.py shim reaches it. Census: tools/r133/census.md.
THIS REPO IS UNLIKE THE OTHER VISUELS: it has no ficelle/ copy and imports nothing of Ficelle's; its tools drive Playwright directly, most on real Chrome (channel="chrome"), several also Firefox, five Safari through safaridriver. A driver call or launch option missing in ficelle-rs's lib (the Chrome channel, a headed window under cage) goes on Ficelle's board, #browser, and this part waits on it.
EACH FILE: its argv, printed lines, written files and exit the Python's. Its path stays as a two-line shim (CLAUDE.md, .atelier/packs.toml and .atelier/notes/*.md name them), never renamed. A check that has a --control keeps it biting. The Python replaced is kept as tools/r<N>/old_<name>.py; parity in a scratch `git clone --shared` of origin/main served on your own port: exit, stdout (ports, pids, seconds masked) and pictures (pixel-equal) the same on the tree, on each --control and on one planted fault each, run twice. Then python_left --lower in the last commit.
OUT: Ficelle's code; any change to what a tool checks, shoots or at what width; the other parts of r133.
Discovered while: r133, the census-and-cut of this visuel's own Python (Ficelle r1814, Simon's Q4 B)."""
FX_Q = "FX"
PARTS = [
 ("F", "foundation: this visuel's Rust crate, its shims, python_left, and the gate check_sites.py with its test",
  O("check_sites") + T("test_check_sites"), ["ficelle:r2131"],
  """WANTED: the home every later part ports into, proved on the push gate. This repo carries no Ficelle copy and no ficelle.lock: settle how its crate pins ficelle-rs's lib from what r2131 writes in docs/rust-port.md ("A visuel's own crate"); if r2131 covers only a visuel with a lock, ask Simon which way (adopt a lock with no vendored copy, or a git dependency on a tag) before building. Create the crate (rust/, Cargo.lock committed, built --locked, the target dir r2131 settles); a shim helper so tests/<x>.py and tools/<x>.py become two lines running the binary; a python_left gate (the live .py outside tools/r<N>/, tests/r<N>/, tests/renders/: 43 files, 8,160 lines at 4dbd871, tools/r133/live.txt; fails a new one or more lines; --lower; --control plants one). Then port the gate: tools/check_sites.py (dig and DNS, no browser) and tests/test_check_sites.py, every scratch page refused or let through as now.
DONE WHEN: python3 tools/check_sites.py and python3 tests/test_check_sites.py run through their shims in a fresh worktree of origin/main with the Python's lines and exits on the tree and on each scratch page; python_left fails its --control. CLAUDE.md's Run and test lines still work as written."""),
 ("Z", "the two one-offs nothing runs, frozen as records under tools/r<N>/",
  O("render_diff_probe", "inviolia_live_takes"), [],
  """WANTED (Q3 A, ficelle r1814: probes frozen as their ticket's record, never ported): render_diff_probe.py is r41's proof (only a comment in tools/render_pages.py:40 names it: rewrite to 'proved by r41'); inviolia_live_takes.py holds the takes Simon chose from on r90 (.atelier/notes/inviolia.md:29 says so: point it at tools/r90/). git mv each under tools/r<N>/ of its ticket. Before moving, git grep origin/main again (.atelier/ and .claude/ included): one that something runs is not frozen, it goes back to its area's part with a note.
DONE WHEN: git grep on origin/main finds no live path to them; the census (or python_left, once F is in) drops these 2 files.
NO RUST in this part."""),
 ("N", "names and registers, no browser: check_names, check_registry and test_check_names",
  O("check_names", "check_registry") + T("test_check_names"), ["F"],
  """NOTE: network tools (RDAP, Wikipedia, Wikidata, the French registers). tests/test_check_names.py runs with no network: its stubs become the Rust test's, and the network failures it covers (r80, r88: a dropped connection is not a hit) stay covered. Parity on the names in .atelier/notes and the scratch names of the test, network masked by the stubs; one real run each side for the live path."""),
 ("I1", "the site picture fetchers: gobelin_images and the five that import it",
  O("gobelin_images", "new_site_images", "inviolia_images", "source_eclat_images", "dernier_prix_images", "racine_images"), ["F"],
  """NOTE: gobelin_images is the library the five others import (fcntl lock, urllib, its JSON). Named by every site's notes and packs as how a site gets real pictures (CLAUDE.md 'A new company'). Parity: the same requests in the same order (a local stub server) and the same files written, byte-equal; racine_images's vignette pixel-equal (PIL)."""),
 ("I2", "the computed pictures and planes: courtepaille_images, dernier_prix_bois, dernier_prix_corps",
  O("courtepaille_images", "dernier_prix_bois", "dernier_prix_corps"), ["F"],
  """NOTE: courtepaille_images and dernier_prix_bois use numpy and courtepaille_images Python's random: a seeded Mersenne Twister must give the same draws, or the part shows that the pictures committed are reproduced pixel-equal some other way; say which in the close. dernier_prix_corps writes planes into dernier-prix/configurateur.css: the written file byte-equal."""),
 ("R", "the render and page tools: render_pages, its test, shoot_element, check_pages, lighthouse_page, check_courtepaille_egg",
  O("render_pages", "shoot_element", "check_pages", "lighthouse_page", "check_courtepaille_egg") + T("test_render_pages"), ["F"],
  """NOTE: render_pages is the most named tool here (every site's notes, CLAUDE.md, seven check tools import or name it): its argv, its file:// and http pairs at its widths and its picture names byte for byte. tests/test_render_pages.py proves two runs at once each keep their own tree (r36's server borrow): keep that. render_pages runs real Chrome (channel="chrome"): if ficelle-rs cannot launch it, that is a Ficelle ticket first. lighthouse_page runs Lighthouse by subprocess: only its own Python moves."""),
 ("T", "the take makers: new_site_takes and icon_takes",
  O("new_site_takes", "icon_takes"), ["R"],
  """NOTE: new_site_takes is how a new company's mock-up is shown to Simon (CLAUDE.md: the option's letter on a band that covers no word): its sheet pixel-equal to the Python's on the three sites it last made. icon_takes --shipped OUT is the ICON line's 16 px read (.atelier/packs.toml:18)."""),
 ("C1", "the Chrome-only motion checks: check_badge, check_trombone, check_source_eclat",
  O("check_badge", "check_trombone", "check_source_eclat"), ["R"],
  """NOTE: check_badge and check_trombone are imported by their *_browsers tools (part W1): keep what those call reachable until W1 switches (the Python stays beside the shim, or W1 lands with it). Each is a pack's MOTION/BADGE/SCRIPT line: its fallbacks and widths the same, its failing cases still failing."""),
 ("C2", "the coffin configurator's check: check_configurateur",
  O("check_configurateur"), ["R"],
  """NOTE: 493 lines, the coffin's turning, options and the total read in pixels; imported by check_configurateur_browsers (W2), check_configurateur_safari and its test (S3): keep what they call reachable until they switch."""),
 (FX_Q, "decide how the six Firefox halves leave Python",
  [], [],
  """WANTED: Simon's answer, asked on this card (atelier ask), before any W part builds. ficelle-rs's driver is Chromium over CDP; six tools here also drive Firefox through Playwright (check_trombone_browsers, check_badge_browsers, check_configurateur_browsers, check_racine, check_racine_frames, check_inviolia; cage_run runs the first three under cage. Firefox found r59's background-clip break that Chrome hid). Options: A, Ficelle's driver gains Firefox over WebDriver BiDi (Firefox's own protocol, no Playwright; a Ficelle #browser part first); B, these Firefox halves stay Python and Playwright for good, listed in python_left as kept; C, the Firefox half is dropped.
DONE WHEN: the answer is on this card and the W parts' details carry it (atelier update); under A, the Ficelle ticket is raised and each W part --after it.
OUT: building anything."""),
 ("W1", "the Firefox-against-Chrome tools for Merlin's clip and Gobelin's badge: cage_run, check_trombone_browsers, check_badge_browsers",
  O("cage_run", "check_trombone_browsers", "check_badge_browsers"), ["C1", FX_Q],
  """NOTE: run headed under cage (no window on screen), Chrome and Firefox; --control flat|gold must still fail. The way Firefox is driven is the FX part's answer."""),
 ("W2", "the coffin's Firefox-against-Chrome tool: check_configurateur_browsers",
  O("check_configurateur_browsers"), ["C2", "W1", FX_Q],
  """NOTE: --control flat|counter|hollow must still fail; uses cage_run (W1). The way Firefox is driven is the FX part's answer."""),
 ("W3", "the root list's envelope checks: check_racine, check_racine_frames",
  O("check_racine", "check_racine_frames"), ["R", FX_Q],
  """NOTE: Chrome and Firefox; --control flat|big (check_racine) and early|clip (check_racine_frames) must fail. check_racine is imported by tests/test_check_racine_safari.py (S2): keep it reachable until S2 switches."""),
 ("W4", "Inviolia's scroll camera and live map check: check_inviolia",
  O("check_inviolia"), ["R", FX_Q],
  """NOTE: Chrome and Firefox, the stops by wheel, --live. The way Firefox is driven is the FX part's answer."""),
 ("S1", "the Safari driver and three Safari checks: safari_driver, check_trombone_safari, check_badge_safari, check_inviolia_safari",
  O("safari_driver", "check_trombone_safari", "check_badge_safari", "check_inviolia_safari"), ["F"],
  """NOTE: safaridriver over WebDriver HTTP, no Playwright; they run on the macOS runner (skill test-windows-mac), so the binary must build and run there: prove one run on it, its --extract read the same as the Python's on a kept log. safari_driver is imported by check_racine_safari, check_configurateur_safari and their tests (S2, S3): keep it reachable until they switch."""),
 ("S2", "the root list's Safari check and its test: check_racine_safari, test_check_racine_safari",
  O("check_racine_safari") + T("test_check_racine_safari"), ["S1", "W3"],
  """NOTE: the test runs the tool's scripts and pixel read in Chrome before a macOS minute is spent (Playwright, channel="chrome"); its planted breaks (tools/r123/break_reads.py, r129) must still fail it."""),
 ("S3", "the coffin's Safari check and its test: check_configurateur_safari, test_check_configurateur_safari",
  O("check_configurateur_safari") + T("test_check_configurateur_safari"), ["S1", "C2", "W2"],
  """NOTE: 674 + 202 lines: if it proves too big for one session, split it under its own ref before building. The test's planted breaks (r123, r129: the lid marker count) must still fail it."""),
]
CLOSE = ("X", "close: no live Python left but the shims and what FX keeps; Ficelle's close told",
  [], None,
  """WANTED: once every other part is done, rerun the census (live .py outside tools/r<N>/, tests/r<N>/, tests/renders/): only the two-line shims stay, plus what the FX part's answer keeps. git grep origin/main for `playwright` and `import ` in live .py: none but those. Then note on ficelle r1832 that entreprises-fictives is off Python.
DONE WHEN: python_left --lower at its floor; every command in CLAUDE.md's Run and test block runs through its shim with the Python's exit; ficelle r1832 told.
Discovered while: r133, the census-and-cut of this visuel's own Python (Ficelle r1814, Simon's Q4 B).""")
refs = {}
def add(key, title, files, after, extra, common=True):
    n = sum(LINES.get(f, 0) for f in files)
    head = "Rust port EF %s: %s" % (key, title) + (" (%d file%s, %d lines)" % (len(files), "s" if len(files) > 1 else "", n) if files else "")
    detail = ("FILES (lines at origin/main %s): " % BASE + ", ".join("%s %d" % (f, LINES.get(f, 0)) for f in files) + "\n" if files else "") + extra.strip() + "\n" + (COMMON if common else "")
    aft = [refs[a] if a in refs else a for a in (after or [])]
    cmd = ["atelier", "add", "--agent", os.environ.get("ATELIER_AGENT", ""), "--parent", "r133", "--tags", "shared", "--title", head, "--detail", detail]
    if key != FX_Q: cmd.append("--deep")
    if aft: cmd += ["--after", ",".join(aft)]
    if DRY:
        print(head, "| after", aft); refs[key] = key; return
    out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    m = re.search(r"\b(r\d+)\b", out.stdout)
    if not m: sys.exit("add failed for %s: %s %s" % (key, out.stdout, out.stderr))
    refs[key] = m.group(1); print(refs[key], head, "| after", aft)
seen = [f for p in PARTS for f in p[2]]
assert len(seen) == len(set(seen)), "a file in two parts"
assert set(seen) == set(LINES), ("missing", sorted(set(LINES) - set(seen)), "extra", sorted(set(seen) - set(LINES)))
for p in PARTS: add(*p)
add(CLOSE[0], CLOSE[1], CLOSE[2], [refs[p[0]] for p in PARTS], CLOSE[4], common=False)
if not DRY: json.dump(refs, open(os.path.join(HERE, "filed.json"), "w"))
