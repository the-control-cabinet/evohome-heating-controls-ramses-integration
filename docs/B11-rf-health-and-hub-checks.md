# B11 · RF Health: Gateway Position, Signal Strength and the Controllers' Own RF Check

[← Back to README](../README.md)

**Status (16 Nov 2026): every controller-to-device link tested is excellent. The weak signals seen in Home Assistant are the path to the RAMSES gateway only. Gateway on firmware 0.5.3-jc1: one RF stall in ten days, recovered automatically.**

## 1. Gateway moved to a central position (12 Nov)

The gateway left the dining-room laptop for the first-floor landing, stand-alone on a USB charger (Wi-Fi/MQTT). Wi-Fi improved from −60…−70 to −48 dBm. Signal at the gateway (ramses_cc `best_rssi` / `last_known_rssi`), selected devices:

| Device | Before | After |
|---|---|---|
| Upstairs controller | — | −47 |
| Radiator BDR91 (13:000002) | −76 | −61 |
| Office wall stat | −80 | −60 |
| Bedroom 3 TRV | −77 | −60 |
| HCC80R | — | −60…−62 |
| Downstairs controller | — | −86 |
| Left hot water BDR91 (13:000001) | — | −84 |

The right cylinder's CS92 transceiver, temporarily lying on the floor, was hung on the wall where its pattress box will go: **−102 → −67 dBm** (~35 dB). Lesson: height, an upright antenna and clearance from joists and pipes matter far more than distance.

## 2. Reading the signal numbers

- **Single-packet readings of −95 to −105 dBm are glitches.** ramses_cc's device-health notifications (3, then 7 "very weak" devices on 15 Nov) came from single packets; a minute later the same devices read −54 to −69.
- **Consistently weak at the gateway** (across a day): Dining T87RF (−72…−82), Play Room T87RF (−76…−83), Master En-suite T87RF (~−87), Lounge T87RF (~−78), downstairs controller, Family room T87RF. The Master Bedroom wall stat stays where it is (owner's decision).
- These figures are **gateway-side**. They decide how well HA hears the system, not how well the heating works (§3).

## 3. The controllers' own RF check (16 Nov)

Installer menu → **RF COMMS CHECK** → *RF test zones / heat demand / hot water*. The controller keeps sending while the screen shows "An RF test message is being sent"; mains devices answer on their LED (1-5 flashes), and the controller summarises two-way actuators as Excellent / Good / Poor / Not received. Battery devices must first be put into their own test mode (HR92: button, turn the dial to *rf check*, press); otherwise they read "Not received" because they are asleep. **Never press DELETE on these screens** (it unbinds the device), and avoid the T87RF's long-press menu (*bnd* = binding).

| Controller | Device | Result |
|---|---|---|
| Downstairs | HCC80R (zone test; all 8 LEDs) | 5 / 5 |
| Downstairs | UFH / boiler BDR91 (heat demand) | 5 (red LED variant) |
| Downstairs | Right hot water BDR91 | 5; hot water test: *Actuator (two-way) total 2, Excellent 2* |
| Upstairs | Radiator BDR91 (heat demand) | 5 |
| Upstairs | Left hot water BDR91 | 5 |
| Upstairs | Master Bedroom HR92 (in its own rf check) | Excellent |

The left hot water BDR91 reads −84 dBm at the gateway but 5/5 from its controller: **the heating's own radio is healthy**; only the gateway's view is marginal. Data: [data/rf-comms-check-2026-11-16.csv](../data/rf-comms-check-2026-11-16.csv).

## 4. Fault logs

- **Downstairs:** only *BATTERY LOW, 00* (3 Nov → cleared 4 Nov; 12 Nov 11:13 → cleared 13:46). Its controller has rechargeable cells and no battery symbol, so 00 is most likely the zone 00 wall stat (Lounge): batteries to replace. **Nothing on 15 Nov**, consistent with §2 of [B10](B10-schedules-in-home-assistant.md).
- **Upstairs:** *BATTERY LOW, 00* active since 15 Nov 11:01, with a crossed-battery (not charging) symbol: the controller's own pack. Ordinary AA cells had been fitted after the batteries-out restart; the controller only charges **rechargeable NiMH** cells. Older entries (30 Oct comms faults on the heat-pump/appliance relay, hot water valve and an actuator, all restored the same afternoon) date from the October re-setup.

## 5. Gateway firmware and monitoring

- **0.5.3-jc1** (local build: PR #44 TX refill fix + TX limits + watchdog reboot): ~6-16 Nov, **one RF stall** (15 Nov 19:34), recovered by the HA watchdog's soft `reset` within ~16 s. Two longer outages on 8 and 10 Nov were the laptop it was then plugged into losing power, not the stall.
- **Radio-gap logger threshold raised 60 → 120 s** (16 Nov), matching the *receiving* sensor; a 60 s silence is normal on a quiet system and had inflated the counter (213). Counter reset.
- The serial logging script (resending debug commands after a reboot) is retired: the stick no longer has a serial connection. An upstream update for #50 is drafted but not posted.

## 6. Per-device "not heard" monitoring (16 Nov)

Package [config/ha-ramses-device-not-heard.yaml](../config/ha-ramses-device-not-heard.yaml) and card [config/ha-ramses-device-health-card.yaml](../config/ha-ramses-device-health-card.yaml):
- Once a minute, every `ramses_cc` device status entity with a `last_seen` attribute (controllers, BDR91s, CS92s, wall stats, TRVs, HCC80R; 37 devices) is checked: hours since the gateway last heard it, last-known and best signal. Built from `integration_entities`, so new devices join automatically.
- A device silent for longer than a threshold helper (6 h to start, **3 h since 19 Nov**) is written to the logbook at once; a **phone message at 08:05 only when the list of silent devices has changed** (one message per problem), and a clear when they recover.
- A statistics sensor keeps the **longest silence over 72 h**: after night 1 it was 1.98 h (the CS92s are the quietest, ~1-2 h). The threshold gets tightened just above that ceiling after a few nights.
- After the junction box was re-energised (17 Nov) every device was heard again within 0.34 h.

## 7. A hot water relay left unpowered (19 Nov)

- **What happened:** the left cylinder's hot water BDR91 (`13:000001`) was taken off its backplate during mounting work (~15:40) and not refitted. Off its backplate a BDR91 has no mains and no radio. The upstairs controller noticed only when it next needed the relay: at the 18:30 evening window it got no reply and logged **`dhw_actuator_communication_lost` at 18:40**. The left cylinder sat at a 17-20 °C bottom probe all evening; the 21:30 digest showed it at 39 %.
- **Why nothing alerted:** the RAMSES not-heard check needs 3 hours of silence and then messages the phone only at 08:05. The controller's own fault was visible in Home Assistant through the **cloud integration** (`status.activeFaults` on the hot water entity), but nothing watched it.
- **Fix:** relay refitted 22:13; it was heard at once, the fault cleared, and a 1-hour boost reheated the cylinder. A new **Evohome hub faults** alert now passes on any fault either controller reports (relay lost, battery, sensor) within one cloud update: [plant doc 15](https://github.com/the-control-cabinet/heating-plant-monitoring-esphome/blob/main/docs/15-alerts.md#changes-19-nov-2026). Its first "all cleared" message arrived after the refit.
- **Lesson:** the controller that depends on a device knows first. Radio-silence monitoring stays as the second line (it covers devices the controller only hears occasionally).

## 8. Gateway antenna (27-29 Nov 2026)

The gateway stick hears some devices at −80 dBm (enough, with little margin). Two antenna changes, same stick position, judged from the device-health card (last RSSI per device):
- **A larger unmarked antenna (27 Nov 14:42 → 21:37): worse** on most devices (e.g. Master en-suite HR92 −74 → −87, office HR92 −54 → −64, the boiler relay −60 → −69). Most likely a 2.4 GHz Wi-Fi antenna, tuned for the wrong band. Original refitted.
- **An 868 MHz 3 dBi SMA antenna (28 Nov ~13:15): kept.** Overnight (29 Nov ~09:20) vs the original (28 Nov 09:42):

| Device | Original | 868 MHz antenna |
|---|---|---|
| Left cylinder CS92 (07:000001) | −80 | **−57** |
| Boiler relay, upstairs (13:000002) | −67 | **−55** |
| Dining T87RF | −80 | **−68** |
| Play room T87RF | −80 | −79 |
| Master bedroom HR92 | −79 | −75 |
| Master en-suite HR92 | −71 | −63 |
| Master en-suite T87RF | −63 | −74 |
| Bedroom 3 T87RF | −52 | **−36** |
| Bedroom 3 en-suite HR92 | −45 | −62 |
| Lounge T87RF | −58 | −65 |

15 of 20 compared devices stronger, **median +4 dB, none below −80** (three were at −80). Single readings swing ±5-10 dB (one −87 the first afternoon was a one-off). ramses_cc's own weak-signal notice lists the remaining weakest (Play room T87RF, Master bedroom HR92, a Guest en-suite T87RF at −83); all are heard normally.

**Lessons:** buy antennas by band (868 MHz), not by size; judge on many devices and a full night, not one reading.

## 8a. Judge a link by its median, not its worst packet (1 Dec 2026)

ramses_cc raised "1 weak signal device: 34:000005 RSSI −104 dBm (very weak)" for the Bedroom 3 wall stat, which sits on the other side of the same wall as the gateway. The per-device spread from the packet log showed it is the **strongest device in the house** (median −38 dBm, best −36). Every device has an occasional −104 to −111 packet (a corrupted or colliding packet), and the notice is raised from a single one. House-wide medians were −38 to −74 dBm, all healthy after the antenna change. **Rule: judge a link by its median over a day; ignore a single worst packet.**

Per-device count, median, best and worst from the packet log (Home Assistant SSH add-on; busybox tools; adjust the path to your packet log):

```bash
sed -nE 's/^[^ ]+ ([0-9]{3}) +(RQ|RP|I|W) --- ([0-9]{2}:[0-9]{6}) .*/\3 \1/p' /config/packet_log.log \
 | sort -k1,1 -k2,2n \
 | awk 'function out(){printf "%s packets=%d median=-%d best=-%d worst=-%d\n",p,n,x[int((n+1)/2)],x[1],x[n]}
        $1!=p{if(p!="")out(); p=$1; n=0} {x[++n]=$2+0} END{if(p!="")out()}' \
 | sort -t= -k3,3n
```

The first three-digit field on each line is the RSSI without its minus sign; the device is the first address after `---` (the sender).

## 9. Controller batteries (28 Nov 2026)
Both controllers re-celled with **AA NiMH 2000-2400 mAh**, the only cells the manual allows (the dock charger is sized for them). The downstairs controller's old cells were **over 2500 mAh**, outside the specification, which explains why it never seemed to charge fully on its dock. Wall stats and HR92s stay on lithium or alkaline (not NiMH). No battery-low flags anywhere (27 Nov check).

## 10. A relay comms fault after a heating-circuit isolation (10 Dec 2026)

To work on the left cylinder's zone valve, the **whole heating circuit** was switched off at the consumer unit twice (head off, head back on). Every BDR91 on that circuit power-cycled. At 16:46, nine minutes after power returned, the downstairs hub raised **"Hot Water (Downstairs Hub, Right Cylinder): DhwActuatorCommunicationLost"**: the right cylinder's hot-water BDR91 (13:036609), a relay nobody had touched.

- RAMSES entities for all four BDR91s showed the same "last reported" second: a bulk refresh by the integration, not proof that a relay was transmitting. With the packet log off, it can't confirm RF on its own.
- A hot-water boost doesn't force a call when the cylinder is above setpoint minus its differential (57 °C against 60), so it can't be used as a comms test then.
- **Fix:** pressing the BDR91's button switches the relay by hand **and sends the hub a message**; the fault cleared within a minute (17:16-17:17). Press again to hand control back. The hub then owned the relay again; the evening window didn't call (cylinder stayed above ~55 °C), so the first scheduled call after the fault is the next morning's.
- The actuator for the **left** cylinder carries a label saying "right": labels near the cylinders are not reliable; trace by data.

**Lesson.** After isolating the heating circuit, expect a relay comms fault for up to about an hour; a press of the relay's button clears it without touching bindings.

## Addendum 15 Dec 2026: two relays remounted near a cylinder - what Home Assistant stops hearing

Both hot water BDR91s (13:036609, 13:073145) were remounted on a pattress near a cylinder on 14 Dec. Measured two ways:

| | Before (3-9 Dec) | After (14-15 Dec) |
|---|---|---|
| Switches seen by HA vs the wired valve-drive inputs | right 48/48, left 28/28, no lag | 2 of 6 wrong on each (one off seen 7 h late, one 06:00 call missed, one call 19 min late) |
| Replies heard per request (packet log) | 92 % / 89 % | 70 % / 61 % (45 min, 7-11 frames each) |
| Median signal | −67 / −70 dBm | −64 / −81 dBm |

The unmoved underfloor relay was also 13 dB weaker in the short sample, so the radio figures are indicative; the switch counts are the firmer evidence. Honeywell: at least 30 cm from metal objects including boiler housings and wall boxes, never on a metal box. **Control was unaffected** - the hub drives the relays and the valves opened on time - so the placement was accepted, and every plant alert that used these relay states now uses the wired valve-drive inputs. Reopen trigger: a hub fault DhwActuatorCommunicationLost (the hub-to-relay link). The packet log ran 45 min and was switched off by the same script (options flow, as in B12).

**Lessons.** HA's relay state is a listener's view, not the control path: measure it against a wired signal before trusting it. A packet-log parser should print sample lines - the first one matched nothing (signed RSSI such as `-55`).

## Addendum 16-17 Dec 2026: a radiator valve silent for a week behind a normal-looking zone

**What it looked like.** A first-floor bedroom zone (05) showed a room temperature, a setpoint and schedule changes as usual, so nothing looked wrong. Its demand sensor had **no valid value for at least seven days**, and on five spells the room sat 0.4-1.3 K below setpoint for up to 4.5 h with demand blank throughout. The zone's temperature comes from its wall thermostat (T87RF), not the radiator valve, so the zone carried on looking healthy while the valve said nothing.

**Fix.** New batteries and a refit (the valve's screen had shown no low-battery warning). Demand appeared at once (0.0 at 10:18), a local setpoint of 22 reached HA as a temporary override at 10:19, demand rose to 100 % within two minutes and the upstairs boiler relay switched on. The next two calls (07:03 and 17:51 the following day) were 92 % and 95 % within a minute of the setpoint rising. Cause not proven: cells too weak to transmit but fine for the display, or a radio that needed a restart. The old cells stay out, so a repeat would point at the valve itself.

**Lessons.**
- A zone sensed by a wall thermostat hides a dead radiator valve: check each valve's demand stream, not just the zone.
- A blank demand is not "zero demand": only a spell below setpoint proves anything.
- HA stores state changes, so a valve sitting at 0 % sends no new rows; prove it alive with a setpoint above the room temperature.

## Addendum 23 Dec 2026: the remounted hot water relays, a week on

From 16 to 23 Dec, against the wired valve inputs: 39 switched spells, **1 missed and 4 "off" messages seen more than 5 minutes late**, against about one in three missed just after the remount. Nothing was changed, so the improvement has no known cause. Reheats were never affected, and the plant alerts stay on the wired inputs. Counted monthly.
