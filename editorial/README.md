# LAT V3.01 · Review build

From the repository root install dependencies with npm install --prefix editorial --no-package-lock, then run python editorial/build.py and python verify.py. Serve dist via HTTP. This overlay uses the tracked V2.02 pages as input. If regenerating them from scratch run build.py then refine.py first. The Sites archive includes the built pages. GitHub stores the overlay source and pinned direct dependencies. Keep main on V2.02 until acceptance.

Edit slots.json for image numbers and descriptive text. IDs refer to asset-sources.json, with 0 reserved for george.jpg. The menu and map intentionally reuse selected images. Map images are thematic and have no location claims. Mapcarta source paths in journal.js identify representative points, not boundaries. Solid and dotted connections distinguish the northern sequence from other destinations only. Review before publication.
Install fonttools and brotli with pip before building for the Material Symbols subset.
