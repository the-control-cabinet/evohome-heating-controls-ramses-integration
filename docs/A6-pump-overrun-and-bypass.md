# A6 · Pump Overrun and the Missing Automatic Bypass (Likely Non-Compliance)

[← Back to README](../README.md)

Raised by the Resideo course (TRVs, bypasses, pump overrun) and checked against the boiler's own installation manual.

## The boiler
**Ideal Logic+ System S30**, GC 41-750-68, manufactured **11/05/2017**: the **first-generation** Logic+ System (not the later System2, which lists an automatic bypass among its features). Installation and servicing manual: July 2016, UIN 215353.

## What the manual requires
- Where the system has **TRVs on all radiators or two-port valves**, **a bypass circuit with an automatic bypass valve must be fitted**.
- The alternative it gives: radiators totalling **at least 10 % of the boiler's minimum output** (6.1 kW, so about **0.6 kW**) left permanently open on twin lockshield valves.
- Standard features listed: frost protection and a daily pump exercise, with **no** built-in automatic bypass.
- Pump overrun: **2 minutes** after the burner stops.

## This system
| Factor | State |
|---|---|
| Radiators | **HR92 on every radiator** (none permanently open) |
| Zone valves | **Five two-port valves**. TF and MF latched open; UF and both cylinder valves close when satisfied |
| Automatic bypass valve | **None found** in the plant room |

**As built (2017-18):** at the end of every heating period **all five valves closed** and the pump overran into a closed system. The bypass requirement applied from day one.

**Now:** better, not solved. With TF and MF latched open, the radiator circuits stay open unless **every HR92 is shut at once** (a warm house, or hot water only in summer). A latched valve may also not be fully open ([F14](https://github.com/the-control-cabinet/fdd-rules-heating-plant/blob/main/docs/01-rules.md)).

## Fault history (read 30 Oct 2026)
Function + RESTART held for 5 s shows the last three faults: **F1, FU, F1**.

| Code | Meaning | Cause on this system |
|---|---|---|
| **F1** ×2 | Low system pressure | The **known slow pressure leak**: the sealed circuit is topped up about every two weeks |
| **FU** | Flow/return difference > 50 °C (no circulation) | The boiler's **flow and return isolation valves left shut** after a plumber's visit; reopened |
| L1 | Overheat / no-flow lockout | **Not recorded** (only three entries are kept) |

No L1 is mildly reassuring about the bypass, not conclusive.

## Evidence still to gather
2. A search along the boiler's **flow and return** pipework (and airing cupboard, manifold area) for an ABV.
3. The **Benchmark checklist**, if it survives.

## Gas Safe visit list
1. **Bypass:** fit an automatic bypass valve, or leave one radiator ≥ 0.6 kW open on twin lockshields.
2. **Slow pressure leak:** find it. Check the boiler's own **pressure relief valve discharge pipe** outside; a relief valve lifting as the system heats is a common hidden cause.
3. **Boiler expansion vessel:** check and recharge (a low charge makes pressure swing and the relief valve lift).
4. **Inhibitor:** test and re-dose after repeated top-ups (fresh water dilutes it and brings in oxygen).
5. **Boiler earth:** the supply flex has no earth core ([A4](A4-junction-box-survey-and-wiring.md#core-level-map-ring-markers-fitted-31-oct-2026)); prove the earth path and fit a flex with a CPC.

## Remedy for the bypass (Gas Safe engineer, at the next service)
- Fit an **automatic bypass valve** between flow and return, set per the boiler's minimum flow, **or**
- Put **twin lockshields on one radiator of at least about 0.6 kW** (remove its HR92), ideally one in the hall or landing.

Pre-Evohome radiator valve types (whether a landing radiator was originally TRV-free) are unknown and not recoverable.

## Monitoring hook
FDD rule **F13 (overrun with no flow path)** watches for flow temperature rising during overrun, or a lockout shortly after a call ends, using the boiler flow NTC and the boiler switched-live opto input.

## Measured: short cycling without a bypass (7-9 Nov 2026)

The plant-monitoring clamp and flow/return probes now show what the missing bypass does in practice:

| Condition | Burns | Pattern |
|---|---|---|
| UFH only open (weekend day) | **37 starts by 14:00**, ~47 s per burn | Flow ~68-70 °C, return ~28-32 °C, **ΔT 35-40 K** |
| Weekday morning, UFH only | 10 starts in 31 min of firing | ~3 min per start |
| Radiators + cylinders open | **One ~40 min burn** | ΔT ~15 K |

With only the UFH zone valve open, the boiler sees too little flow, overheats its flow quickly and cycles. The Ideal Logic+ System manual requires an **automatic bypass** where every radiator has a TRV or two-port valve (or one radiator with twin lockshields at the 10% minimum load, ~6.1 kW minimum output for the S30). The boiler has no bypass of its own (frost protection and the daily pump exercise only).

**Interim options, in order:** (1) remove one TRV head in a room that tolerates heat (the manual's alternative), (2) the installer-menu minimum pump speed (P1/P7, default 70%) later. **Fix:** an ABV at the Gas Safe visit. Flow temperature stays at 70 °C until then (65 °C as a later, separate step, limited by the 58 °C cylinders).

## Addendum (12-16 Nov 2026)

- **12 Nov morning, radiators only:** 37 starts by 08:30, 9 in the last hour; long burns only when radiators and UFH call together (12 Nov evening: 91 starts, 5.3 h firing).
- **15 Nov 04:15-04:37, flow-confirmed:** ~50 s burns every ~2.6 minutes with only the radiators calling. Details and the boiler-state findings: [plant monitoring doc 16](https://github.com/the-control-cabinet/heating-plant-monitoring-esphome/blob/main/docs/16-boiler-states-short-cycling-and-v3.md).
- **Settings in the meantime:** upstairs cycle rate 6 → 3/h and minimum on 1 → 5 min (14 Nov); hot water overrun 5 min on both controllers (gives the boiler's pump overrun somewhere to go). Lowering the flow temperature would make cycling worse. The bypass remains the fix.

## Addendum (19 Nov 2026): what the bypass will and won't fix

The fix above was written as "the bypass". The data since then splits the problem in two:

| | Automatic bypass valve | Open radiator / loop |
|---|---|---|
| Flow path when the valves and TRVs shut (pump, overrun, **re-powering the TF/MF zone valve heads**) | **Yes**: required before the heads go back on | Only while guaranteed open |
| Heat taken away, so burns last longer | **No**: bypassed water comes straight back hot | **Yes** |

- **Flow-starved cycling** (7-9 Nov, UFH only: ΔT 35-40 K, ~47 s burns) is where a bypass helps: the boiler gets a minimum flow.
- **Load-limited cycling** (19 Nov evening, UFH only with the screed warm: flow − return **0.3-2.6 K**, 7 starts an hour) isn't: the mixing valve injects only a trickle and the boiler has almost nothing to heat. A bypass adds flow, not load; an open floor loop didn't help either.
- **The TPI floor:** each controller's relay windows (3 an hour, 5 min minimum on) are boiler starts by design; no bypass changes them.

So the automatic bypass stays **required** (for the zone valve heads and the overrun) and **helps** the worst burns, but it is not expected to end short cycling on its own. Two open-load trials started on 19 Nov (Lounge UFH loop, Landing radiator), with the method and first results in [plant doc 18](https://github.com/the-control-cabinet/heating-plant-monitoring-esphome/blob/main/docs/18-bypass-trials-open-loads.md). The service questions now include the boiler's **anti-cycle time**.

## Addendum (5 Dec 2026): two bypasses, two jobs

- **The automatic bypass (boiler side)** keeps water moving through the boiler when the zone valves and TRVs close: radiator-side short cycling (already eased by the open towel rail and pump speed P1) and boiler protection, and it allows Phase 2.
- **It can't help the underfloor manifold.** The UFH pump circulates its own circuit; the boiler-side bypass is upstream of the mixing fitting, so none of its flow reaches the loops.
- **A manifold differential bypass is missing** (photos): with a fixed-speed pump, a thermostatic mixer and nine actuated loops, single-zone calls leave the mixer starved of flow and the manifold sits at 59-63 °C. It goes on the plumber's list with the automatic bypass. Neither fixes UFH-only cycling or the hub's run-on; that is Phase 3 ([B9](B9-ufh-and-radiator-behaviour.md#addendum-5-6-dec-2026-why-the-hcc80r-and-the-hub-drift-apart)).

