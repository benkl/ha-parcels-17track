<p align="center">
  <img src="custom_components/parcels_17track/brand/icon.png" width="128" height="128" alt="Parcels for 17TRACK logo">
</p>

<h1 align="center">Parcels for 17TRACK</h1>

<p align="center">
  Every parcel at a glance in Home Assistant, with a dashboard card, notifications and services, built on the official <a href="https://www.home-assistant.io/integrations/seventeentrack/">17TRACK integration</a>.
</p>

<p align="center">
  <a href="https://hacs.xyz"><img src="https://img.shields.io/badge/HACS-Custom-41BDF5?logo=homeassistantcommunitystore&logoColor=white" alt="HACS"></a>
  <a href="https://github.com/benkl/ha-parcels-17track/releases"><img src="https://img.shields.io/github/v/release/benkl/ha-parcels-17track?sort=semver" alt="Release"></a>
  <a href="https://github.com/benkl/ha-parcels-17track/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/benkl/ha-parcels-17track/validate.yml?label=validate" alt="Validate"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/benkl/ha-parcels-17track" alt="License"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/card-dark.png">
  <img src="docs/images/card-light.png" alt="Parcels card: counts by status, parcels with their latest event, delivered parcels folded away and an add form" width="400">
</picture>

## Features

- **Card** with counts by status, then each parcel with its latest event, place and age. Parcels that need you come first.
- **Out for delivery**, which 17TRACK doesn't report itself, detected from the carrier's wording.
- **Notifications** for new, on its way, out for delivery, ready for pickup, delivered and problem. Tapping one opens the parcel.
- **Add parcels** from the card, also as a non-admin user.
- **Auto-archive** of delivered parcels after a number of days.
- **Sensors, services and an event** for your own automations. Parcel states survive restarts, so nothing is notified twice.
- English and German.

## Install

Set up the built-in **17TRACK** integration first.

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=benkl&repository=ha-parcels-17track&category=integration)
[![Add integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=parcels_17track)

1. Install **Parcels for 17TRACK** in HACS and restart Home Assistant.
2. Add the integration and pick your 17TRACK account.

<details>
<summary>Manual install</summary>

Copy `custom_components/parcels_17track` from the [latest release](https://github.com/benkl/ha-parcels-17track/releases/latest)
to `config/custom_components/`, restart and add the integration.
</details>

## Options

**Settings → Devices & services → Parcels for 17TRACK → Configure**

| Option | Default | |
| --- | --- | --- |
| Refresh interval | 30 min | 5–360 min. |
| Send notifications to | | Notify services, e.g. `notify.mobile_app_pixel_9`. Empty: events only. |
| Notify about | all | New, on its way, out for delivery, ready for pickup, delivered, problem. |
| Archive delivered parcels after | 3 days | Runs daily at 04:00. `0` turns it off. |
| Out-for-delivery keywords | EN, DE, FR, IT, ES, NL | Comma separated. Add your carrier's wording if a parcel isn't detected. |

Companion app notifications are grouped: each parcel updates its own notification.

## Card

The card is registered with the integration, so there is no resource to add. Pick **17TRACK Parcels** in the card picker, or:

```yaml
type: custom:parcels-17track-card
entity: sensor.17track_parcels_open_parcels
title: Parcels
```

| Option | Default | |
| --- | --- | --- |
| `entity` | required | The *Open parcels* sensor. |
| `title` | | Header text. |
| `icon` | `mdi:package-variant-closed` | Header icon. `""` hides it. |
| `show_delivered` | `true` | Delivered parcels, folded away. |
| `show_add_form` | `true` | Tracking number, name and *Add*. |

Tap a parcel to open it on 17TRACK; ⟳ refreshes right away.

## Entities

One device per 17TRACK account:

| Entity | State |
| --- | --- |
| `sensor.17track_parcels_open_parcels` | Open parcels. All parcels are in its `parcels` attribute. |
| `sensor.17track_parcels_in_transit` | In transit, including out for delivery and no data yet. |
| `sensor.17track_parcels_out_for_delivery` | Out for delivery. |
| `sensor.17track_parcels_ready_for_pickup` | Ready for pickup. |
| `sensor.17track_parcels_delivered` | Delivered, not yet archived. |
| `sensor.17track_parcels_problems` | Alert, delivery failed or expired. |
| `sensor.17track_parcels_last_update` | Last successful poll (diagnostic). |
| `binary_sensor.17track_parcels_delivery_today` | On while a parcel is out for delivery. |

## Services and events

| Service | Fields |
| --- | --- |
| `parcels_17track.add_parcel` | `tracking_number`, optional `name` |
| `parcels_17track.archive_parcel` | `tracking_number` |
| `parcels_17track.refresh` | |

With more than one account, add `config_entry_id`.

Every change fires `parcels_17track_changed` with `type` (`new`, `in_transit`, `out_for_delivery`, `ready_for_pickup`,
`delivered`, `problem`), `state`, `previous_state`, `tracking_number`, `name`, `info_text`, `location` and `url`:

```yaml
triggers:
  - trigger: event
    event_type: parcels_17track_changed
    event_data:
      type: ready_for_pickup
actions:
  - action: tts.speak
    target:
      entity_id: tts.home_assistant_cloud
    data:
      media_player_entity_id: media_player.kitchen
      message: "{{ trigger.event.data.name }} is ready for pickup."
```

## How it works

The integration doesn't log in to 17TRACK itself. It reads the account of the core integration on your interval,
sorts the parcels (problems, out for delivery, ready, in transit, delivered), compares them with the last state stored
on disk, and notifies only about real changes.

**Empty list?** Check that the parcels are in your 17TRACK account and not archived, then run `seventeentrack.get_packages`
under Developer tools → Actions. Diagnostics leave out tracking numbers, names and places.

## Development

```bash
pytest -q tests
node --check custom_components/parcels_17track/frontend/parcels-17track-card.js
```

CI runs hassfest, the HACS validator and the tests.

## benkl cards

The card shares its [design language](https://github.com/benkl/benkl-design) with
[Skyscape](https://github.com/benkl/skyscape-weather-card) (weather),
[Pollinator](https://github.com/benkl/pollinator) (pollen) and
[Hygrometer](https://github.com/benkl/hygrometer-card) (temperature and humidity).

[MIT](LICENSE) © Benjamin Kleinert · Not affiliated with 17TRACK.
