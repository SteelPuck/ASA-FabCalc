ASA FabCalc v1.0.0 — First production release

Deployment: upload index.html, sw.js, manifest.webmanifest, icon-192.png and icon-512.png to the root of the existing ASA-FabCalc GitHub Pages repository. The README, validation record and Python tests are development records; they are not needed for hosting. After deployment, tap the installed app's version number and choose Update now when available.

Scope: the user-tested v0.9.1 calculation engine and interface, with production version identifiers and release notes updated. No new features or Easter eggs. Storage keys, icons and offline/update mechanisms retained.

Archive this ZIP as the production baseline. For a future rollback, republish the baseline under a new version identifier so installed clients can detect it.

Testing: Python with Playwright and Chromium at /usr/bin/chromium; run each test_*.py from the extracted directory. See VALIDATION.txt. Verify critical fabrication dimensions independently.
