ASA FabCalc v0.6.0 — Calculation history enhancements
Upload index.html, sw.js, manifest.webmanifest, icon-192.png and icon-512.png to the existing GitHub Pages repository root. The README and Python tests are development files only.
History retains the existing local storage key and 100-entry limit. Older entries have no timestamp and are labeled Date not recorded. Edited calculations create new entries; originals remain until deleted. Memory functions are deferred. Calculator and triangle primary layouts remain unchanged.
Tests: python test_calculations.py; python test_triangle.py; python test_diagram_layout.py; python test_history.py (Playwright and Chromium required). Mobile clipboard and live update behavior require device testing.
