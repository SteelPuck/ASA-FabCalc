ASA FabCalc v0.9.1 — Release candidate
Upload index.html, sw.js, manifest.webmanifest, icon-192.png and icon-512.png to the root of the existing ASA-FabCalc GitHub Pages repository. README, validation report and test scripts are optional development files. After successful deployment, use the installed app version check and Update now button.
Scope: validation and corrections only; no intentional interface changes or Easter eggs. v0.7.0 remains the prior user-tested baseline. Existing storage keys and update mechanism retained. Keep the prior package for rollback.
To run tests: Python with Playwright and Chromium at /usr/bin/chromium; run each test_*.py from the extracted directory. The scripts exercise the HTML directly, not a hosted PWA. See VALIDATION.txt for results and limitations.

Correction: selecting another operator before entering the right operand now replaces the pending operator without calculating or losing the left operand. Entered right operands retain normal chaining behavior.
