# BetterNotes website

Static site for BetterNotes: home page and privacy policy in English (root), Spanish (`es/`) and Portuguese (`pt/`).

- `tools/build.py` generates every HTML page from the text in that file. Edit the text there, run `python3 tools/build.py`, commit the result.
- `style.css` follows the app's Orbit palette (dark by default, light follows the device) and its Draw / Insert / Aids / Pages tabs.
- The app is paid and sold only on Google Play, so the home page shows "Coming soon on Google Play". Once it is live, make that label a link to the store page in `tools/build.py`.
- Fonts: Plus Jakarta Sans, SIL Open Font License (`fonts/OFL.txt`).

Publish: Settings > Pages > Deploy from a branch > `main` / `(root)`.

© 2026 BetterNotes. All rights reserved.
