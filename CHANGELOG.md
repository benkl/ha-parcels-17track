# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [1.3.2] – 2026-12-01

### Changed
- Brand icon without the decorative dots, matching the rest of the benkl logo family.

## [1.3.1] – 2026-12-01

### Changed
- New brand icon in the benkl logo family: a taped parcel on an orange tile (source `assets/brand.svg`).
- Shorter README with fresh card screenshots.

## [1.3.0] – 2026-12-01

### Added
- Header icon (`icon`, default `mdi:package-variant-closed`), set in the visual editor next to the title, like the other benkl cards. `icon: ""` hides it.

## [1.2.0] – 2026-12-01

### Changed
- Shared benkl header rule: 12 px between the header and the summary (was 8), and the refresh button overhangs the 24 px header instead of the card using a negative margin, so the title sits at the same height as in every benkl card.
- Line height is 1.2 everywhere in the card (no browser default).

## [1.1.0] – 2026-11-28

### Changed
- The card follows the shared [benkl design language](https://github.com/benkl/benkl-design), like Skyscape, Pollinator and Hygrometer: 4 px grid, seven type sizes, hairlines and the Nordic data palette.
- Summary counts are now figures with uppercase labels instead of pills; rows use 36 px badges and 48 px rows.
- Status colours come from the shared severity scale, with text variants that stay readable in light and dark themes.
- README card previews are screenshots of the real card.

## [1.0.1] – 2026-11-20

### Added
- Brand icon (`brand/icon.png`, `icon@2x.png`) so Home Assistant and HACS show the integration's own icon.
- Manifest `categories` (`productivity_information`) and `connectivity` (`cloud`).

## [1.0.0] – 2026-11-20

### Added
- Config flow linking a 17TRACK account set up with the core integration.
- Options for refresh interval, notify targets, notify events, auto-archive days and out-for-delivery keywords.
- Sensors: open parcels (with the parcel list), in transit, out for delivery, ready for pickup, delivered, problems, last update. Binary sensor: delivery today.
- Services `add_parcel`, `archive_parcel`, `refresh`, usable by non-admin users.
- `parcels_17track_changed` event and push notifications, with parcel states remembered across restarts.
- Bundled `custom:parcels-17track-card` with a visual editor and an add-parcel form.
- English and German translations, plus diagnostics with personal data left out.
- HACS README with banner, card and notification previews, full reference, automation examples and FAQ.
- Issue templates, Dependabot for GitHub Actions, and CI (hassfest, HACS validation, tests).

[1.3.2]: https://github.com/benkl/ha-parcels-17track/compare/v1.3.1...v1.3.2
[1.3.1]: https://github.com/benkl/ha-parcels-17track/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/benkl/ha-parcels-17track/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/benkl/ha-parcels-17track/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/benkl/ha-parcels-17track/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/benkl/ha-parcels-17track/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/benkl/ha-parcels-17track/releases/tag/v1.0.0
