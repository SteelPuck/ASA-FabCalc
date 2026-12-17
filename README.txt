ASA FabCalc v1.3.6
Upload index.html, sw.js, manifest.webmanifest and both icons to GitHub root after confirming redistribution rights.
Shape lookup: factual designations and nominal weights extracted from user-supplied AISC Shapes Database v16.0 (W, C, MC, WT, L, HSS); no full workbook or section properties included. Source: https://www.aisc.org/aisc/publications/steel-construction-manual/shapes-database-v160/ . AISC describes database as available for public use; explicit redistribution permission not confirmed.
Pipe: NPS 1/2 through 12, Schedule 40/80 nominal plain-end carbon steel weights and dimensions, source https://unitedpipe.com/products/steel-pipe/pipe-size-chart/ . Custom round tubing retained for other sizes. Nominal estimates only; verify actual weights independently for lifting/shipping.

Version 1.2.2: cascading structural shape selectors, numeric sorting, valid dependent choices, preserve length and quantity. Pipe and solid material interfaces unchanged.
Version 1.2.3: Structural Shape Reference tool with tiered selectors, published dimensions and schematic cross sections, decimal and rounded fractional equivalents, and transfer to Material weight. Reference data extracted from supplied AISC v16.0 workbook for the existing 1,501 shapes. Pipe uses existing schedule table. Redistribution permission remains unconfirmed. Diagrams are schematic, not to scale.

Version 1.3.1: larger responsive reference schematics, larger high-contrast labels and revised dimension leaders. No reference data or weight logic changes.

v1.3.1: Tools > Stair geometry. Enter total finished rise, riser count (or user-specified maximum riser), and going or total run. Optional nosing projection. Results assume one straight uniform flight. Code reference and layout verification are deferred to subsequent releases. See VALIDATION-v130.txt.

Stair verification: compare any two finished nosing points, view cumulative coordinates, optionally compare a measured distance. No acceptance tolerance or steel offsets assumed.

v1.3.2: Tools > Fabrication QC. Working stair checklist, CNC/manual selection, four expandable stages, checked/issue/N/A statuses, independent inclined spacing, assembly diagonal and measured deviation calculators. No formal records or automatic acceptance tolerances. Working state resets on app reload; no change to existing Stair Geometry or Stair verification tools. New QC check inputs use ordinary text entry for this initial release.

1.3.3: IBC reference preview; see VALIDATION-v133.txt.

1.3.3.1: IBC diagram presentation only; arrowheads, rail top outlines, sloped and horizontal headroom clearance boundary.

1.3.5: OSHA federal general industry (1910) and construction (1926) reference previews. See OSHA-v135.txt. No new network dependencies.

1.3.5.1: fixed ladders in OSHA 1910 and 1926; see LADDERS-v1351.txt. Supersedes v1.3.5.

1.3.6: 2010 ADA Standards reference preview, 32 topics with 24 schematics. See ADA-v136.txt.
