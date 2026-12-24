# Changelog

## [1.23.0] - 2026-12-24 (batch 42)
- B12: 19-24 Dec change log (halves overrides, cold-circulation night). B11 addendum: hot water relay radio, 1 missed of 39. A3 addendum: why the low sensor pocket is acceptable. README status.

## [1.22.0] - 2026-12-18 (batch 41)
- B11 addendum: a radiator valve silent for a week behind a zone sensed by its wall thermostat; revived by new cells and a refit; lessons. B12: 16-18 Dec change log (valve test, service outage, bleed, halves overrides). A3: corrected (the relief valves were kept on 11 Nov). README status.

## [1.21.0] - 2026-12-15 (batch 40)
- B11 addendum: remounted hot water relays measured against wired inputs and a packet log; accepted, alerts moved off the radio. B9 addendum: phantom calls follow the TPI cycle; radiator zones asking at setpoint sized (13 min/day). B12: 15 Dec change log (Play room trial, packet log 45 min). README status.

## [1.20.0] - 2026-12-14 (batch 39)
- B9: recovery corrected (~0.8-0.9 K/h while calling, not 0.33); addendum on what ends a burn and the underfloor BDR91 binding reopened. B12: planned boiler-relay binding trial (2 Jan) with rollback. README status.

## [1.19.0] - 2026-12-13 (batch 38)
- B9 addendum: hub moderation measured at the underfloor primary (~12 % relay time at 58-73 % demand; ~0.33 K/h recovery) and phantom underfloor calls (FDD F23).
- B10 addendum: schedules read as run from setpoint history (get_zone_schedule exposes no attribute), what they show, and a timed `ramses_cc.set_system_mode` one-off.
- B12: change log 11-13 Dec (Heating Off tests; no settings changed; schedule rework open). README status.

## [1.18.2] - 2026-12-10 (batch 35)
- B11 §10: relay comms fault (DhwActuatorCommunicationLost) after a heating-circuit isolation, why the entities couldn't prove RF, why a boost can't test it above the differential, and the button fix. Journal; README where it stands.

## [1.18.1] - 2026-12-09 (batch 34, repo review)
- Review fixes: README leak figures updated (~0.02-0.07 bar/day, 1.2 bar basis, underfloor side, Hall share not heat-driven).

## [1.18.0] - 2026-12-09 (batch 32, includes batch 31)
- **B9:** optimum start makes Dining's single-zone mornings (alone 54-153 min from ~04:35); lesson 12.
- **B12:** 8-9 Dec change log (Hall block 2; RAMSES packet log OFF via the options-flow API; Dining decision pending). Tool `ramses_packet_log_off.py`.
- **D1 and README:** Dining / Play room decision item.

## [1.17.0] - 2026-12-07 (batch 31)
- **B9:** a one-zone day (Hall boost): real heating vs demand, the Hall stalled 0.8 K short at ~70 % demand / ~15 % heating; minimum on time vs demand scaling; why Evohome struggles with underfloor heating here (radiator-first TPI, cautious moderation, assumes decoupled modulating plumbing, coarse timing, genuine limits); what closes the gap; lessons 10-11.
- **B12:** change log 7 Dec (Hall dose; no setting changes during the blocks; interim options queued).
- **D1 and README:** interim underfloor setpoint/schedule item; Phase 3 minimum on time tuning.

## [1.16.0] - 2026-12-06 (batch 29)
- **B9:** why the HCC80R and the downstairs hub drift apart: measured pump/relay mismatch (2.1 h overlap of 4.4 h), live readings, 1 h 45 min of hub run-on with every zone at 0 %, and the manuals and protocol behind it (central control moderates the UFH controller's demand; the synchronous/asynchronous setting doesn't apply here). Lessons 8-9.
- **A6:** two bypasses, two jobs; the manifold differential bypass is missing.
- **B12:** change log 3-6 Dec (Hall override for the leak test, weekend hot water windows to 11:30 on both hubs, Hall on/off blocks, Dining 19.5 °C confirmed).
- **D1 and README roadmap:** Phase 3 baseline; Dining item closed; manifold bypass added.

## [1.15.3] - 2026-12-03 (batch 25)
- `config/rebuild_evohome_1.sh` updated for HA 2026.12.0 (evohome-async 3.4.0, manifest 0.0.3); B4: the `evohome_1` copy rebuilt from 2026.12.0 and verified, backups removed.

## [1.15.2] - 2026-12-03 (batch 24)
- **B4:** HA 2026.12 broke core Evohome because the `evohome_1` copy pinned evohome-async 3.1.0 against core's 3.4.0 (the pre-update version check was skipped). Error, quick fix (pin to 3.4.0 after comparing both libraries' APIs), the rebuild still to do, and the lesson. Ramses Extras note updated (debugger to be used).

## [1.15.1] - 2026-12-02 (batch 23)
- Masking note: masked for readability only (RAMSES-II has no authentication; proximity-only risk accepted).
- **Leak verdict** in the known plant issues and roadmap: the underfloor isolation test (30 Nov-2 Dec) puts the leak on the underfloor side; Hall loop test next.
- **B11 §8a:** judge a link by its median, not its worst packet (a −104 dBm warning for the strongest device in the house) with the per-device packet-log command.

## [1.15.0] - 2026-12-01 (batch 22)
- **README restructured:** headline results and where it stands up front; the dated story moved to the new [docs/J1 project journal](docs/J1-project-journal.md).
- **Corrections:** known plant issues (8 tundish events, one merged leak row with what has been ruled out, lagging part 1, bypass interim); the gateway connectivity section closed (stall decoded, moved to the landing, antenna); results and roadmap ticked (Stage 1a, opto board, pump P1 and flow 65 °C, legionella at 60 °C, fault history read); ramses_cc 0.61.4 in the diagram; gateway issue #50 vs PR #44; boiler supply flex earth added to the safety roadmap.
- **Privacy:** two unmasked hot water sensor IDs removed from the repository history.
- Spelling: Centerstore (Center's cylinder range).

## [1.14.0] - 2026-12-01
- B12: zone heat demand 12-29 Nov from long-term statistics; change log 30 Nov-1 Dec (underfloor isolation test with the downstairs zones at 12 °C; transmitters moved). No hub settings changed.
- A3: transmitters on pattress boxes, probe leads extended, sensor-failure fault while disconnected.
- README: latest and still open.

## [1.13.0] - 2026-11-29
- B11 §8: gateway antenna: an unmarked larger antenna was worse; an 868 MHz 3 dBi antenna kept (15/20 devices stronger, median +4 dB, none below −80). §9: controller cells (2000-2400 mAh NiMH; the old >2500 mAh cells explain the downstairs controller never charging fully).
- B12: change log 27-29 Nov; UFH-relay-as-boiler-relay trial ruled out.

## [1.12.1] - 2026-11-27
- B12: Dining weekday morning setpoint 19.0 → 19.5 °C (26 Nov 19:33) and its first morning (19.2 held vs 18.4).

## [1.12.0] - 2026-11-26
- B12: relay roles and the binding plan: the upstairs radiator BDR91 proven to be the boiler relay (history 13-25 Nov and a clean afternoon test 26 Nov), the downstairs UFH BDR91 a heating zone valve with no minimum on time; plan Now / Phase 2 (rebind after the bypass and the radiator valve heads) / Phase 3 (HA/OpenTherm). Current settings 26 Nov; change log 22-26 Nov (Play room schedule and 19 °C, schedule record, failed-ignitions alert, pump 100 % trial, relay test); current trials (towel rail first result).
- B9 addendum: the Dining sensor move made no difference; the Play room at 19 °C closed the evening gap; optimum stop explains its early drops; the Dining morning plateau and the 19.5 °C recommendation; 48-s UFH pulses; one-radiator short calls; lessons 6-7.
- A1, B2: the "Boiler demand" rows corrected to the two relays' actual roles. D1: update 26 Nov.
- data/evohome-schedules-record-2026-11-23.txt: all 20 schedules as read from the controllers (room names anonymised).
- README: short version, architecture table.

## [1.11.0] - 2026-11-22
- B9 addendum: replacement Lounge actuator fitted and proven (21 Nov); the Lounge loop A/B test (Test B's override landed on the Lounge) and the 19-22 Nov data check: an open UFH loop is not a cure for UFH-only cycling; the Dining wall stat in the stairwell downdraught, moved 22 Nov; lessons 4-5. Lesson 3 updated (HCC80R output entity IDs renamed to match their names, 19 Nov).
- B12: current settings 22 Nov (right cylinder weekday window 06:00-09:30); change log 19-22 Nov (Landing radiator trial end, HA update, Dining trial, Test A/B windows, actuator, towel rail trial, Dining sensor move and setpoint).
- B4: HA 2026.11 and the `evohome_1` copy rebuilt for evohome-async 3.1.0; new `config/rebuild_evohome_1.sh`; standing rule.
- config/ha-ufh-hcc80r-demand.yaml: entity ID rename note.
- README: short version updated.

## [1.10.0] - 2026-11-19
- B8 §8: the steep zone-to-relay demand curve is Evohome's own: same curve on both controllers and both relay roles with load scaling disabled, following the highest zone; binding ruled out (masked evidence). D1: 19 Nov update and OpenTherm design input (HA decides the UFH relay from real zone demands, Evohome as fallback).
- B9 addendum: the Lounge door-end loop traced to a failed thermal actuator (swap test between zone 2's ports, then open circuit at the bare cores); the HCC80R's red-flashing resync after power-on; output sensor IDs vs names.
- B11 §7: the left hot water relay left unpowered (~15:40-22:13): the controller's fault at 18:40, why nothing alerted, the new hub-fault alert; not-heard threshold 3 h.
- B12: settings 19 Nov (left weekday hot water 06:00-09:30); change log for 19 Nov including the excluded windows and the two open-load trials.
- A6 addendum: the bypass adds flow, not load; flow-starved vs load-limited cycling; the TPI floor.
- README: short version, known issues, roadmap.

## [1.9.0] - 2026-11-18
- A4 §8: junction box Stage 1a as built (17 Nov): Wago bars and joints W1-W8, the W + joint + slot marker scheme, W8 built early so IN8 works now, re-energising and the relays' behaviour after the power cut; open earth-bar items. New data/junction-box-wago-map.csv.
- B8 §7: the 14 Nov output map; stray zones 7/8 identified from the setpoint message and fitted to two wall stats; the per-output broadcast shortening from 016 to 012 (and stopping when idle), and the decoder now reading any length. config/ha-ufh-hcc80r-demand.yaml updated (masked IDs).
- B9 addendum: downstairs advanced load scaling disabled (17 Nov 09:14) with the evidence and the first morning's result; HCC80R binding lessons (green/red slots, a hub binding fills both, the wrong first re-bind caught in the packet log); the Lounge door-end loop.
- B11 §6: per-device "not heard" monitoring (new config/ha-ramses-device-not-heard.yaml and ha-ramses-device-health-card.yaml).
- B12: settings 18 Nov; change log for ALS, the HCC80R clean-up and the junction box isolation.
- D1 update; device inventory (HCC80R outputs since 14 Nov); README short version.

## [1.8.0] - 2026-11-16
- 12-13 Nov detail: docs 02/03/04/05/08/13 addenda (NTC offset, clamp AC check, GPIO6 boiler gauge and gauge boxes, long-term statistics and the daily cold-minimum decay check, inlet span checks with a tyre gauge, ADC-pin filtering lesson, 5 V decoupling, outlet NTC position, mains and inlet-group losses, tundish counter history, GPIO21); hardware/gauge-box; hot water card v4.
- New B10: schedules in Home Assistant: the schedule card, snapshot/restore package and write guards; the 15 Nov hot water write that reported success but was rejected (final ack `FF` vs `00`); the controllers' own DHW record (byte 0 = `01`) vs ramses_rf's (`00`); the "– OVERRIDE" screen title red herring; the read path proven after re-enabling sending and clearing the cache; reported upstream as ramses_cc #1427; card v5/v5.1 (hot water read-only, "sent – not confirmed" + Confirm from hub, override marker) and package v4.
- New B11: RF health: gateway moved to the landing (12 Nov) and signal before/after; the CS92 transceiver hung on the wall (−102 → −67 dBm); single-packet "very weak" readings are glitches; the controllers' own RF comms check (every link tested 5/5 or Excellent) and both fault logs (battery entries; the upstairs controller's ordinary AA cells); jc1 ten-day result (one stall, auto-recovered); radio-gap logger 60 → 120 s.
- New B12: controller settings and change log: 14 Nov (upstairs TPI, downstairs overrun) and 16 Nov (hot water 60 °C both; upstairs priority off, warm weather saver, sunny rooms); hot water windows verified from the controllers' data; decisions and the Sat 21 review.
- B9 addendum: the Lounge/Family loop-label swap confirmed and fixed by rebinding (12 Nov), the stored-schema UFH circuit mapping fix (14 Nov), Utility warmth from the manifold, Hall vs Landing, Family/Dining morning shortfall watch.
- config: evohome-schedule-card.js (v5.1), evohome_schedule_backup.yaml (v4), loader (?v=6), card settings; ha-gateway-automations.yaml gap threshold 120 s. data: rf-comms-check-2026-11-16.csv.
- README: status, short version, document map; D1 roadmap updated.

## [1.7.0] - 2026-11-11 (evening)
- A3 addendum: the low CS92 pocket assessed (evidence, pros and cons, alternatives rejected), stratification readings (negative = artefact), legionella options (60-61 °C setpoint vs weekly pasteurising reheat), new hot water windows, Evohome naming.
- B9: the Lounge/Family loop-label swap hypothesis and the Utility room warming without demand; one-zone-at-a-time loop test.
- D1: legionella decision, left/right mapping checks, loop test, gateway move raised in priority (missed CS92 reports, delayed hub state), cloud integration stall; notifications done.
- Graphs: the evening's UFH chain and zones (B9), the CS92 reports arriving in steps (D1).
- B0: the cloud integration stalling after repeated HA restarts. README: vessels, inlet gauges, tundishes and paste done.

## [1.6.0] - 2026-11-11
- A6: measured short cycling without a bypass (starts, burn lengths, ΔT by condition) and the Ideal manual's bypass requirement; interim options.
- New B9: advanced load scaling Normal → Partial (F9 valve demand and optimum-start leads before/after); the Lounge UFH fault (red sensor slot and heat-going-elsewhere leads).
- A3: CS92 heat-transfer paste, stratification measured with the plant-monitoring outlet NTCs, left/right reheat difference, Centerstore settings (3.5 bar pressure reducing valve and pre-charge, 6 bar expansion relief valve), probe lead extension.
- D1 roadmap: heating-behaviour items and HA notifications.

## [1.5.0] - 2026-11-06
- B6: gateway RF stall diagnosed and fixed in a local build. Tx-off test (no stalls listen-only); serial capture; 0.5.3 / testb / testc / jc1 comparison; testc's debug lines and decoded backtraces (`tx_fifo_work` polling the TX ISR queue in `FRM_TX`: a stuck transmit, not an RX stall); the solid LED is the TX LED; jc1 (PR #44 + safety nets) two nights, ~3,300 transmissions, no stalls. Watchdog section updated to the multi-retry version.
- firmware/ramses_esp-jc1: patch and notes (binary not published); data/firmware-stall-comparison.csv.
- B8 (new): HCC80R demand decoding: per-zone vs per-output messages, the ramses_cc numbering mix-up, MQTT-decoded zone/output sensors plus zone temperature/setpoint sensors, the F9 valve-demand curve, hot water priority and setback/optimum-start observations.
- config/ha-ufh-hcc80r-demand.yaml (HA package) and config/ha-ufh-dashboard-card.yaml; device inventory: HCC80R output allocation.
- README: status, short version and document map.

## [1.4.0] - 2026-11-02
- B6 rewritten: gateway health measured from RF traffic (the MQTT online status can't see outages); the RF stall on the updated firmware (Wi-Fi and MQTT up, `cmd` answers, soft `reset` cures it; same on PC USB and wall adapter); timing pattern; upstream #50 with #48/#49; auto-restart watchdog and the repeat-guard lesson.
- B4: gateway firmware update over USB (browser flasher, addresses, partition check); `!V` reply and the RF stall added to known issues.
- config/ha-gateway-monitoring.yaml, ha-gateway-automations.yaml, ha-gateway-card.yaml; data/gateway-rf-stalls.csv.

## [1.3.0] - 2026-10-31
- A4: core-level map of the 9-way strip and the switched-live joint (ring markers 00-93, cable codes); HCC80R supply confirmed; boiler flex found to have no earth core; cylinder panel and HW relay cable earths cut at entry; tidy-up plan updated (6-way and SL block → Wagos W1-W7 in printed mounts).
- A6: boiler fault history (F1 ×2 slow leak, FU closed isolation valves, no L1) and the Gas Safe visit list.
- A3/A7: cylinder data plate (pressures, element rating, high limit), Cotherm part and cut-out band, immersions one at a time.
- data/junction-box-core-map.csv.

## [1.2.2] - 2026-10-29
- Cylinder boxes clarified: the lower box has two pockets; the upper box is a circular opening with no pocket.

## [1.2.1] - 2026-10-29
- A8: terminal-level wiring schematics (SVG) for all three stages, alongside the control-logic views.

## [1.2.0] - 2026-10-29
### Added
- A4 Junction box survey and wiring: safe isolation, the four demand paths, 9-way / 6-way / switched-live terminal maps, cable core colours, BDR91 terminals, cylinder panels, colour-misuse findings and the planned tidy-up.
- A5 As-built controls vs Evohome, with a reversal procedure and commissioning tests (from the 2018 notes, corrected by the survey).
- A6 Pump overrun and the missing automatic bypass (Ideal Logic+ System S30 manual requirement, evidence to gather, remedy).
- A7 Immersion backup: Cotherm swap procedure with a bench continuity pre-check.
- A8 Wiring schematics in three stages: as built (2017-18), Evohome (2018 to now, as surveyed), planned 2026 tidy-up with opto taps.
- data/junction-box-terminal-map.csv; survey photos in docs/images (metadata stripped).
### Changed
- Cylinder high-limit cut-out safety check closed (verified in series on both cylinders).
- Design record corrected: UFH relay drives the UF zone valve; TF/MF heads fitted but disconnected with override latched; hot-water relays switch the TS715Si output, so the timer gates hot water.
- A3: CS92 location (top pocket of the element head), heat paste, Cotherm history, cylinder stats as an upper limit.
- Roadmap: bypass, valve position, re-energisation checks and the junction box tidy-up; opto inputs re-scoped. "Centerstore" corrected to "Centerstore".

## [1.1.1] - 2026-10-28
- Links to the now-published heating plant monitoring repo.

## [1.1.0] - 2026-10-28
- Roadmap: OpenTherm section replaced by links to the supervisory layer, optimum start/stop, PID rig and OpenTherm control repos.

## [1.0.1] - 2026-10-27
- Gateway firmware version removed from the public docs (fingerprinting hygiene).

## [1.0.0] - 2026-10-26
### Added
- Part A: system design, 2018 installation and commissioning (binding reference), DHW cylinders and sensor placement with an open safety check.
- Part B0: cloud Evohome integration (Aug 2026), two-controller `evohome_1` workaround, cloud limitations, RTL-SDR exploration leading to RAMSES-II.
- Part B: RAMSES-II integration (gateway set-up, schema, HA entities, upgrade, Tx audit, reliability investigation, issues).
- Part C: permanent 5 °C override fault case study (timeline, hypotheses, packet-log audit, fix, RCA, lessons).
- Roadmap: plant-room works (expansion vessels and relief valves, cylinder inlet pressure gauges, tundish sensors, lagging, slow pressure-loss diagnosis), monitoring (boiler CT clamp, BDR91 opto inputs, DHW outlet NTCs), cylinder cut-out verification, gateway connectivity, OpenTherm via DIYLESS/ESPHome with HA logic and PID, plant-room monitoring (separate repo).
### Notes
- RAMSES device IDs masked with consistent placeholders; firmware issue referenced without its number.
- Replaces the planned separate repos `evohome-ramses-rf-integration` and `evohome-5c-override-fault-case-study`.
