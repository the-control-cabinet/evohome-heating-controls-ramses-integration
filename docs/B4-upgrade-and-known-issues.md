# 04 · Upgrade and Known Issues

[← Back to README](../README.md)

## 0.60.4 → 0.60.10

| | 0.60.4 | 0.60.10 |
|---|---|---|
| UFH zone heat demand | Missing (ramses_cc issue **#1154**) | ✅ All zones report demand |
| ramses-rf library | matching | pinned `ramses-rf==0.60.10` in the manifest |

**Method:** HACS → ramses_cc → Redownload → choose 0.60.10, then a full restart. Check with:

```
grep '"version"' /config/custom_components/ramses_cc/manifest.json
```

**Lesson:** the symptom (UFH zones with no demand) looked like a schema or binding problem. Checking the integration's issue tracker first found it was a known defect with a fix already released.

## Gateway firmware update (USB, browser flasher)

Done on 2 Nov 2026 with the browser-based esptool flasher (Chrome/Edge on Windows), stick on USB:

| File | Address |
|---|---|
| bootloader | `0x0` |
| partition table | `0x8000` |
| OTA data (initial) | `0xd000` |
| application | `0x10000` |

**Check the partition table first:** the addresses above match a layout with the factory app at `0x10000` (2 MB) and OTA slots at `0x210000` / `0x410000`. A different layout needs different addresses.

**After flashing:** confirm the version on the `info/version` topic, Tx working, RF traffic flowing. Then monitor it ([B6](B6-gateway-reliability.md)): the update fixed Wi-Fi reconnection but exposed an RF stall.

## Home Assistant 2026.11 and the `evohome_1` copy (21 Nov 2026)

The second controller runs through a copy of core Evohome under the domain `evohome_1` ([B0](B0-cloud-integration.md)). HA 2026.11 moved core Evohome from **evohome-async 2.1.0 to 3.1.0**, so the old copy would have pinned the old library beside the new one.

**Procedure used:**
1. Before the update, check the new release's `homeassistant/components/evohome/manifest.json` for the evohome-async version.
2. If it changed: download that release's Evohome files, change only `DOMAIN: Final = "evohome"` → `"evohome_1"` in `const.py`, write a custom-component manifest (domain `evohome_1`, its own version, the new requirement), keep the old copy as a backup, then update HA straight away (the new code needs the new core). Script: [`config/rebuild_evohome_1.sh`](../config/rebuild_evohome_1.sh) (kept current: change the release tag and the evohome-async version for each HA release that moves it).
3. After the update: both hubs' entities present, schedules and setpoints reading, no Evohome errors in the log.

Result: both hubs fine on 2026.11.2; the old copy kept for a week, then deleted. **Standing rule:** check the evohome-async version before every HA update.

## Home Assistant 2026.12: the rule skipped, and what happened (3 Dec 2026)

The standing rule above was **not** applied before the 2026.12.0 update. 2026.12 moved core Evohome to **evohome-async 3.4.0**, while the `evohome_1` copy still pinned **3.1.0**. At startup the custom component's requirement reinstalled 3.1.0 over 3.4.0, and **core Evohome failed to import**:

```text
AttributeError: module 'evohomeasync2' has no attribute 'ApiCallErrorReason'
Setup failed for 'evohome': Unable to import component
```

The second controller (`evohome_1`) kept working; the first hub's cloud entities went unavailable. The RAMSES-II side (`ramses_cc`) was unaffected throughout.

**Quick fix used:** both library wheels were downloaded and compared. Everything `evohome_1` imports from 3.1.0 still exists in 3.4.0 (constants, typedefs, public names and every exception class, the renamed ones served as deprecated aliases); only an unused login hint (`HINT_BAD_CREDS`) was dropped. So the copy's manifest pin was changed to `evohome-async==3.4.0` (backup kept) and HA restarted: both hubs back, no Evohome errors.

**Rebuilt the same day (13:15):** the copy was rebuilt from the 2026.12.0 core files with the procedure above ([`config/rebuild_evohome_1.sh`](../config/rebuild_evohome_1.sh), now for 2026.12.0: manifest version 0.0.3, `evohome-async==3.4.0`), then HA restarted: both hubs live, no Evohome errors. The previous copy and the pin backup were deleted once it was confirmed. **Lesson:** the version check takes a minute; skipping it cost an hour and a half-working heating integration.

## Known issues to work around

| Issue | Effect | Workaround |
|---|---|---|
| ramses_cc **#1241** | A `get_zone_schedule` timeout can silently stop Tx until a full HA restart | Don't use that service |
| ramses_cc **#1242** | An integration reload can show the wrong hub mode | Restart rather than reload |
| `2E04` not answered | System mode null in ramses_cc | Use the cloud integration's mode |
| `!V` command not recognised | On every reconnect ramses_cc sends `!V` (an evofw3 version query); the ESP gateway replies `ESP_ERR_NOT_FOUND` | Harmless; ignore |
| Gateway RF stall (upstream #50) | RF stops while Wi-Fi and MQTT stay up | Auto-restart watchdog over MQTT ([B6 §4](B6-gateway-reliability.md#4-automatic-recovery-watchdog)) |

## Rejected tools

- **evohome-async CLI** (schedule export): hit Honeywell's HTTP 429 rate limit, so it was abandoned.
- **Ramses Extras:** mostly HVAC (ventilation) features. Its **Ramses Debugger** (traffic analyser, packet-log explorer, HA-log cross-filter) is the relevant part; installed, to be set up with only that feature enabled (3 Dec 2026).
