# Luminary Adventures Tanzania V3.02

Production stays on V2.02 until review. The Sites checkout includes public301 as the immutable input for this edition. To reproduce from a fresh GitHub development checkout with dist containing V2.02, follow editorial/README.md first to build V3.01. On either checkout install with npm install --prefix edition --no-package-lock, then run python edition/build.py and python verify.py. The build moves the original dist into public301 only once. Serve dist/client as static assets alongside the Worker at dist/server/index.js. Never serve the repository root.

The Worker requires the Sites R2 binding BUCKET and a confirmed LAT_ADMIN_EMAIL runtime setting. Keep it unset to disable all uploads. Only use behind Sites identity dispatch. The administrator must sign in to /admin with their approved account. No local simulation identities are shipped. Before public release verify the asset routing, published and restored crops, authentication and storage on the hosted service. The previous image is retained for restore. Older files are retained in storage but not publicly addressable. Plan a retention policy before large imports.

Map outline from Natural Earth via world-atlas 2.0.2. WGS84 representative points from Mapcarta. The route connections are illustrative and the background is photography and brand pattern, not elevation data. Menu, cover and map panels intentionally reuse photographs. Numeric suffixes in inventory.json follow source order. Keep slots stable when reordering. The review includes the six page layouts plus shared navigation. The other routes retain their detail content.

## V3.03

The same build now includes field.py, ten individual detail layouts, 57 photo slots, and a read-only /director. Set LAT_DIRECTOR_EMAIL independently of LAT_ADMIN_EMAIL. The same authorised login can have both roles. Keep both settings in the hosted environment. The role checks depend on authenticated identity headers supplied by Sites. Never forward arbitrary client identity headers from an unmanaged proxy.

Marketing Insights counts opted-in page and link actions in the current tab only. The server stores aggregate daily JSON in BUCKET under counts/YYYY-MM-DD.json, using East Africa Time, keyed by the page index in routes.json. Keep the order stable and append new routes. The period selector reads 7 or 30 days. No identity or message text is included in those counters. Counters are indicative, can include repeat clicks and can miss events when the browser blocks them. Review retention of old aggregate objects and superseded photos before launch. No demonstration numbers are seeded.

## V3.04

Refresh npm dependencies before building. The final pass applies the live apex origin to metadata, adds resource navigation and updates the 15 remaining public routes. There are 81 distinct Media Studio placements. Regional lake polygons are a subset of OpenStreetMap data via @geo-maps/earth-lakes-1km 0.6.0 (ODbL 1.0). The derived database is supplied at /lakes.json. The screen scale is geographic and does not estimate road mileage. The locator is illustrative and should not be used for navigation.

Before releasing, check the deployment target. This project has a public audience and no separate hosted preview URL. A hosted release changes production. After an authorised release, verify anonymous browsing, role access through Sites sign-in, BUCKET persistence and restoration, the opt-in analytics controls, the final messaging handoffs and the canonical domain. Keep the accepted production archive available for rollback.
