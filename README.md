# BetterNotes website

Static site for BetterNotes: home page and privacy policy in English (root), Spanish (`es/`) and Portuguese (`pt/`).

- `tools/build.py` generates every HTML page from the text in that file. Edit the text there, run `python3 tools/build.py`, commit the result.
- `style.css` follows the app's Orbit palette (dark by default, light follows the device) and its Draw / Insert / Aids / Pages tabs.
- The Download button goes to `DOWNLOAD_URL` in `tools/build.py` (the Releases page for now; swap in the Play Store link once the app is live).
- Fonts: Plus Jakarta Sans, SIL Open Font License (`fonts/OFL.txt`).

Publish: Settings > Pages > Deploy from a branch > `main` / `(root)`.

© 2026 BetterNotes. All rights reserved.
