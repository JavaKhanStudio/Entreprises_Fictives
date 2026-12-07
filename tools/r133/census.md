# r133: Entreprises Fictives' own Python, census at origin/main 4dbd871

43 live .py (outside tools/r<N>/, tests/r<N>/, tests/renders/), 8,160 lines; 11 more frozen under tools/r<N>/ (not ported, Q3 A).
No ficelle/ copy, no ficelle.lock, no import of Ficelle's browser.py or shoot.py: Ficelle r1832 does not wait on this repo to drop browser.py, only on Simon's Q4 B (every visuel to Rust).
Drivers: Playwright on real Chrome (channel="chrome") in 15 files, Firefox in 6 (check_inviolia picks it by name, so the table's column shows 5; cage_run runs three of them), Safari through safaridriver (WebDriver HTTP) in 5 checks + safari_driver. ficelle-rs's driver is Chromium over CDP only: Firefox is asked in part FX.
Parts and their order: cut.py beside this (--dry prints them); refs in filed.json.

| file | lines | drives / needs |
|---|---|---|
| tools/check_configurateur_safari.py | 674 | playwright, chrome, safaridriver, PIL |
| tools/check_configurateur.py | 493 | playwright, chrome, PIL |
| tools/check_inviolia.py | 440 | playwright, PIL |
| tools/check_sites.py | 381 |  |
| tools/check_racine_safari.py | 379 | safaridriver, PIL |
| tests/test_check_sites.py | 350 |  |
| tools/check_names.py | 333 | network |
| tools/gobelin_images.py | 331 | PIL, network |
| tools/new_site_takes.py | 267 | playwright, PIL |
| tools/check_trombone_safari.py | 232 | safaridriver |
| tools/check_racine.py | 227 | playwright, chrome, firefox, PIL |
| tools/check_configurateur_browsers.py | 223 | playwright, chrome, firefox, PIL |
| tools/inviolia_live_takes.py | 210 | playwright, chrome, PIL |
| tools/check_trombone.py | 207 | playwright, chrome, PIL |
| tools/check_badge.py | 203 | playwright, chrome |
| tests/test_check_configurateur_safari.py | 202 | playwright, chrome, PIL |
| tools/check_badge_browsers.py | 202 | playwright, chrome, firefox, PIL |
| tests/test_check_names.py | 198 | network |
| tools/check_racine_frames.py | 194 | playwright, chrome, firefox, PIL |
| tests/test_check_racine_safari.py | 190 | playwright, chrome, PIL |
| tools/check_badge_safari.py | 174 | safaridriver, PIL |
| tools/check_trombone_browsers.py | 167 | playwright, chrome, firefox, PIL |
| tools/icon_takes.py | 167 | playwright, PIL |
| tools/courtepaille_images.py | 162 | PIL, numpy |
| tools/check_pages.py | 152 | playwright, chrome, network |
| tools/safari_driver.py | 142 | safaridriver, network |
| tools/dernier_prix_images.py | 131 | PIL |
| tools/check_inviolia_safari.py | 116 | safaridriver |
| tools/render_pages.py | 114 | playwright, chrome |
| tools/source_eclat_images.py | 94 | PIL |
| tools/cage_run.py | 83 |  |
| tools/dernier_prix_bois.py | 75 | PIL, numpy |
| tools/inviolia_images.py | 75 | PIL |
| tools/dernier_prix_corps.py | 74 |  |
| tools/check_source_eclat.py | 73 | playwright |
| tests/test_render_pages.py | 72 |  |
| tools/render_diff_probe.py | 71 | playwright, chrome, PIL |
| tools/lighthouse_page.py | 62 |  |
| tools/check_registry.py | 59 | network |
| tools/racine_images.py | 44 | PIL |
| tools/new_site_images.py | 42 |  |
| tools/shoot_element.py | 40 | playwright |
| tools/check_courtepaille_egg.py | 35 | playwright |
