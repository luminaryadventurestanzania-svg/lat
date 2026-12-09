# LAT Website V2.0

Fresh static public tourism website for Luminary Adventures Tanzania.

## Build and verify

Python 3 standard library only:

    python build.py
    python verify.py
    node --check dist/app.js

Serve `dist/`. On Sites, the tracked `.openai/hosting.json` declares the project and output directory. Source content and templates are in `build.py`; visual components are in `dist/style.css`; interactions in `dist/app.js`; contact configuration in `dist/site-config.json`. Assets are self-hosted under `dist/assets/`.

## Public release LAT-V2.02

Sites version 3 is public. Hosted source commit: 986b8dbe25ae36cb6e60b09ec88caa5d82605271.
31 connected tourism pages, confirmed WhatsApp +255 747 133 654 and info@luminaryadventurestz.com, editorial headings and direct enquiry preparation. No enquiry is sent by the website and appointments are requests only.

## Assets and rights

Original LAT assets supplied by the owner. On 9 December 2026 the owner explicitly confirmed that the supplied NOVELIN font and photography may be included in this public repository. No third-party reference-site assets are used. This confirmation is not an open-source licence or permission for unrelated reuse. Asset provenance is recorded in asset-sources.json. LAT brand colours: #5B3B31, #D3A47B, #FFDEA3, #F9F5F1. NOVELIN headings; Ubuntu body.

## Deployment and rollback

Build and verify using the commands above, then use the Sites source workflow to push, package, save a version and deploy to the existing project. Do not create a replacement project. Main and production represent the accepted public code; development is for subsequent changes. Restore by checking out a release checkpoint and redeploying its matching saved Sites version. Sites version 3 is the public release checkpoint; version 2 is the prior private-staging source.

## Limits

Company registration details and contractual booking terms are not invented. Legal pages describe website functionality; specific travel terms must be supplied by LAT. The admin image manager is a subsequent development change and is not included in this version-3 checkpoint.
