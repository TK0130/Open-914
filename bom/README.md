# 1974 US 914-4 · modeling register

Open [BOM.html](../BOM.html) from a local checkout to search numbers, model codes, plates and CAD status. Expand a row to see notes and its catalog page. This file is generated. See [the workflow](../docs/method.md) for edits.

**3,602 working lines** cover 2,531 distinct nonblank catalog numbers. 192 lines lack a dedicated number. Quantities belong to a catalog position and can include alternatives, kits and service replacements. Never sum these columns for a vehicle order.

**2,795 rows remain unmodeled.** Of the distinct Porsche part numbers, 1,804 have no CAD study or model recorded on any working row. The remaining column counts catalog rows, including alternatives and rows without a number. A study may be incomplete or unverified.

| PET group | EC only | GA only | Both indicated | Review | Working lines | Remaining | Outside |
|---|---:|---:|---:|---:|---:|---:|---:|
| [0 · Tools & labels](0.jsonl) | 0 | 2 | 9 | 12 | 23 | **23** | 125 |
| [1 · Engine](1.jsonl) | 99 | 114 | 40 | 509 | 762 | **575** | 1046 |
| [2 · Fuel, exhaust & heat](2.jsonl) | 13 | 33 | 79 | 102 | 227 | **143** | 287 |
| [3 · Clutch & transaxle](3.jsonl) | 2 | 2 | 15 | 289 | 308 | **279** | 367 |
| [4 · Front axle & steering](4.jsonl) | 0 | 0 | 18 | 170 | 188 | **138** | 114 |
| [5 · Rear axle](5.jsonl) | 0 | 0 | 12 | 60 | 72 | **12** | 17 |
| [6 · Wheels & brakes](6.jsonl) | 0 | 11 | 43 | 126 | 180 | **157** | 137 |
| [7 · Controls & pedals](7.jsonl) | 0 | 4 | 11 | 186 | 201 | **160** | 209 |
| [8 · Body, trim & ventilation](8.jsonl) | 5 | 12 | 165 | 770 | 952 | **705** | 403 |
| [9 · Electrical & accessories](9.jsonl) | 43 | 70 | 90 | 486 | 689 | **603** | 400 |
| **Total** | **162** | **248** | **482** | **2710** | **3602** | **2795** | **3105** |

EC and GA columns show preliminary catalog signals. Review includes shared hardware with no engine printed. Outside rows remain searchable for auditing. The [supplement](supplement.json) adds repair sections and survey tasks without double-counting them as new PET positions.

## Work on file

| Row | Catalog number | Part or reference | State |
|---|---|---|---|
| P077-08 |  | [GACaseR / GACaseL. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits. RegCaseL / RegCaseR. Alternative fit study in cad/ga/Datums.step. Body registration unverified. See cad/ga/BreatherPad.step for GAPadCaseR, GAPadCaseL. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine. See cad/ga/BankCore.step for GAOffsetCaseR, GAOffsetCaseL. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine.](../cad/ga/GA20.step) | Study |
| P077-57 | N 014 532 3 | [GAPumpStud1 / GAPumpStud2 / GAPumpStud3 / GAPumpStud4. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P078-03 | N 012 241 11 | [GAPumpWasher1 / GAPumpWasher2 / GAPumpWasher3 / GAPumpWasher4. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P078-05 | N 011 008 8 | [GAPumpMount1 / GAPumpMount2 / GAPumpMount3 / GAPumpMount4. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P078-47 | N 014 400 3 | [GAFilterStud1 / GAFilterStud2. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P078-58 | N 012 241 11 | [GAFilterLock1 / GAFilterLock2. GA 2.0 oil service study. Only two washers of the shared catalog quantity. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P078-60 | N 011 008 8 | [GAFilterNut1 / GAFilterNut2. GA 2.0 oil service study. Only two nuts of the shared catalog quantity. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P079-36 | 025 101 147 A | [GAStud2R / GAStud2L / GAStud4R / GAStud4L / GAStud6R / GAStud6L / GAStud8R / GAStud8L. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P079-47 | 021 101 147 A | [GAStud1R / GAStud1L / GAStud3R / GAStud3L / GAStud5R / GAStud5L / GAStud7R / GAStud7L. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P080-15 | 021 101 195 | [GASumpDrain. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P080-16 | N 013 805 1 | [GASumpCrush. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P080-20 | 039 101 267 | [GATempPlate. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P080-30 | 039 101 287 | [GATempGasket. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P080-33 | N 013 803 2 | [GATempWasher1 / GATempWasher2. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P080-35 | N 010 210 13 | [GATempBolt1 / GATempBolt2. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P080-37 | 039 101 275 | [GATempGuard. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P083-04 | 039 105 101 A | [GACrank. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits. See cad/ga/BankCore.step for GAOffsetCrank. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine.](../cad/ga/GA20.step) | Study |
| P083-08 | 021 105 209 A | [GATimingPinion. GA 2.0 static valve drive study. Inferred 28 teeth. Flanks and mesh need measurement. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P083-30 | 022 105 273 A | [GAFlywheel. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P083-31 | 021 105 275 | [GALockPlate. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P083-49 | N 014 336 1 | [GAFlyBolt1 / GAFlyBolt2 / GAFlyBolt3 / GAFlyBolt4 / GAFlyBolt5. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P083-56 | 111 105 313 A | [GAPilot. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P083-63 | 039 105 401 | [GARodRF / GARodLF / GARodRA / GARodLA. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P084-09 | 021 105 431 A | [GABushRF / GABushLF / GABushRA / GABushLA. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P084-10 | 021 105 501 B | [GAMain1. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P084-30 | 021 105 531 E | [GAMain2A / GAMain2B. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P084-58 | 021 105 561 A | [GAMain3. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P085-15 | 021 105 591 | [GAMain4. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P085-37 | 039 105 701 | [GAShellARF / GAShellBRF / GAShellALF / GAShellBLF / GAShellARA / GAShellBRA / GAShellALA / GAShellBLA. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P087-07 | 039 198 075 | [GAPistonRF / GAPistonLF / GAPistonRA / GAPistonLA. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P087-21 | PCG 198 175 | [GARing1RF / GARing2RF / GARing3RF / GARing1LF / GARing2LF / GARing3LF / GARing1RA / GARing2RA / GARing3RA / GARing1LA / GARing2LA / GARing3LA. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P087-28 | 022 107 411 A | [GAPinRF / GAPinLF / GAPinRA / GAPinLA. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P089-46 | 039 101 351 E | [GAHeadR / GAHeadL / GAInsertIAR / GAInsertIAL / GAInsertIBR / GAInsertIBL / GAInsertEAR / GAInsertEAL / GAInsertEBR / GAInsertEBL. GA 2.0 valve gear, image study. Seat inserts share the head number. See cad/ga for sources and estimates. See cad/ga/PlugSeats.step for GASeatHeadL, GASeatHeadR. Inclined plug comparison in PlugReview.FCStd. Verify on car. See cad/ga/BankHeads.step for GAOffsetHeadL, GAOffsetHeadR. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine. See cad/ga/RimHeads.step for GAFormHeadL, GAFormHeadR. BoxFit.FCStd is an alternate rocker-box assembly. Verify fit on original parts.](../cad/ga/GA20.step) | Study |
| P090-15 | 021 101 397 | [GARockerStudA1R / GARockerStudA1L / GARockerStudA2R / GARockerStudA2L / GARockerStudB1R / GARockerStudB1L / GARockerStudB2R / GARockerStudB2L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P090-18 | N 012 234 1 | [GARockerRingA1R / GARockerRingA1L / GARockerRingA2R / GARockerRingA2L / GARockerRingB1R / GARockerRingB1L / GARockerRingB2R / GARockerRingB2L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P090-20 | N 011 007 7 | [GARockerNutA1R / GARockerNutA1L / GARockerNutA2R / GARockerNutA2L / GARockerNutB1R / GARockerNutB1L / GARockerNutB2R / GARockerNutB2L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P090-22 | 900 025 008 02 | [GAWasher1R / GAWasher1L / GAWasher2R / GAWasher2L / GAWasher3R / GAWasher3L / GAWasher4R / GAWasher4L / GAWasher5R / GAWasher5L / GAWasher6R / GAWasher6L / GAWasher7R / GAWasher7L / GAWasher8R / GAWasher8L. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P090-30 | 021 101 457 | [GANut1R / GANut1L / GANut2R / GANut2L / GANut3R / GANut3L / GANut4R / GANut4L / GANut5R / GANut5L / GANut6R / GANut6L / GANut7R / GANut7L / GANut8R / GANut8L. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits.](../cad/ga/GA20.step) | Study |
| P090-34 | 021 101 403 A | [GAGuideIAR / GAGuideIAL / GAGuideIBR / GAGuideIBL. GA 2.0 valve gear, image study. Catalog repair guide listed as first oversize. Confirm actual shaft fit and OD. See cad/ga for sources and estimates.](../cad/ga/GA20.step) | Study |
| P090-49 | 039 101 421 | [GAGuideEAR / GAGuideEAL / GAGuideEBR / GAGuideEBL. GA 2.0 valve gear, image study. Catalog repair guide listed as first oversize. Confirm actual shaft fit and OD. See cad/ga for sources and estimates.](../cad/ga/GA20.step) | Study |
| P090-52 | 021 101 471 | [GACoverR / GACoverL. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits. See cad/ga/CycleCover.FCStd and cad/ga/cycle-cover.json. Both modeled lower lips intersect the rocker cups at peak lift. Verify the pressed profile. See cad/ga/PressedBox.step for GAFormCoverR, GAFormCoverL. BoxFit.FCStd is an alternate rocker-box assembly. Verify fit on original parts.](../cad/ga/GA20.step) | Study |
| P090-53 | 021 101 481 | [GACorkR / GACorkL. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits. See cad/ga/cycle-cover.json for predicted rocker interference with the gasket near the lower edge. See cad/ga/PressedBox.step for GAFormCorkR, GAFormCorkL. BoxFit.FCStd is an alternate rocker-box assembly. Verify fit on original parts.](../cad/ga/GA20.step) | Study |
| P090-54 | 021 101 487 | [GABailR / GABailL. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits. See cad/ga/PressedBox.step for GAFormBailR, GAFormBailL. BoxFit.FCStd is an alternate rocker-box assembly. Verify fit on original parts.](../cad/ga/GA20.step) | Study |
| P092-15 | 021 109 021 M | [GACam / GACamGear / GACamFast1 / GACamFast2 / GACamFast3 / GACamFast4 / GACamFast5. GA 2.0 static valve drive study. Parent cam assembly. Gear grade and lobe timing unverified. See cad/ga for sources and limitations. See cad/ga/CycleCam.step for GACycleCam and cad/ga/ValveCycle.FCStd for the 720 degree motion study at overlap. Timing derived from manual data, lift shape estimated.](../cad/ga/GA20.step) | Study |
| P092-30 | 021 109 301 A | [GAPushIAR / GAPushIAL / GAPushEAR / GAPushEAL / GAPushIBR / GAPushIBL / GAPushEBR / GAPushEBL. GA 2.0 static valve drive study. Hollow pushrod shown in plate 113-05. Length based on a replacement. See cad/ga for sources and limitations. See cad/ga/BankRods.step for GAPathPushIAR, GAPathPushIAL, GAPathPushEAR, GAPathPushEAL, GAPathPushIBR, GAPathPushIBL, GAPathPushEBR, GAPathPushEBL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/GA20.step) | Study |
| P092-31 | 021 109 309 G | [GATappetIAR / GATappetIAL / GATappetEAR / GATappetEAL / GATappetIBR / GATappetIBL / GATappetEBR / GATappetEBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P092-43 |  | [GATubeIAR / GATubeIAL / GATubeEAR / GATubeEAL / GATubeIBR / GATubeIBL / GATubeEBR / GATubeEBL. GA 2.0 static valve drive study. Tube geometry follows a 208 mm replacement. Verify revision. See cad/ga for sources and limitations. See cad/ga/BankRods.step for GAPathTubeIAR, GAPathTubeIAL, GAPathTubeEAR, GAPathTubeEAL, GAPathTubeIBR, GAPathTubeIBL, GAPathTubeEBR, GAPathTubeEBL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/GA20.step) | Study |
| P092-53 | 021 109 345 A | [GASealInnerIAR / GASealInnerIAL / GASealInnerEAR / GASealInnerEAL / GASealInnerIBR / GASealInnerIBL / GASealInnerEBR / GASealInnerEBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations. See cad/ga/BankRods.step for GAPathSealInnerIAR, GAPathSealInnerIAL, GAPathSealInnerEAR, GAPathSealInnerEAL, GAPathSealInnerIBR, GAPathSealInnerIBL, GAPathSealInnerEBR, GAPathSealInnerEBL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/GA20.step) | Study |
| P093-01 | 021 109 349 B | [GASealOuterIAR / GASealOuterIAL / GASealOuterEAR / GASealOuterEAL / GASealOuterIBR / GASealOuterIBL / GASealOuterEBR / GASealOuterEBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations. See cad/ga/BankRods.step for GAPathSealOuterIAR, GAPathSealOuterIAL, GAPathSealOuterEAR, GAPathSealOuterEAL, GAPathSealOuterIBR, GAPathSealOuterIBL, GAPathSealOuterEBR, GAPathSealOuterEBL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/GA20.step) | Study |
| P093-12 | 021 109 407 A | [GARockerShaftAR / GARockerShaftAL / GARockerShaftBR / GARockerShaftBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P093-13 | 021 109 415 A | [GASpreadAR / GASpreadAL / GASpreadBR / GASpreadBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P093-16 | 021 109 427 | [GABearingBlockA1R / GABearingBlockA1L / GABearingBlockA2R / GABearingBlockA2L / GABearingBlockB1R / GABearingBlockB1L / GABearingBlockB2R / GABearingBlockB2L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P093-19 | 021 109 435 | [GASideWasherA1R / GASideWasherA1L / GASideWasherA2R / GASideWasherA2L / GASideWasherB1R / GASideWasherB1L / GASideWasherB2R / GASideWasherB2L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P093-22 |  | [GALeverIAR / GALeverIAL / GALeverIBR / GALeverIBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations. See cad/ga/BankRods.step for GAPathLeverIAR, GAPathLeverIAL, GAPathLeverIBR, GAPathLeverIBL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts. See cad/ga/ValveCycle.FCStd and cad/ga/cycle-cover.json. Trial inlet rocker contacts the cover before peak lift. See cad/ga/CupArms.step for GAFormLeverIAR, GAFormLeverIAL, GAFormLeverIBR, GAFormLeverIBL. BoxFit.FCStd is an alternate rocker-box assembly. Verify fit on original parts.](../cad/ga/GA20.step) | Study |
| P093-29 |  | [GALeverEAR / GALeverEAL / GALeverEBR / GALeverEBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations. See cad/ga/BankRods.step for GAPathLeverEAR, GAPathLeverEAL, GAPathLeverEBR, GAPathLeverEBL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts. See cad/ga/ValveCycle.FCStd and cad/ga/cycle-cover.json. Trial exhaust rocker contacts the cover before peak lift. See cad/ga/CupArms.step for GAFormLeverEAR, GAFormLeverEAL, GAFormLeverEBR, GAFormLeverEBL. BoxFit.FCStd is an alternate rocker-box assembly. Verify fit on original parts.](../cad/ga/GA20.step) | Study |
| P093-38 | 022 109 451 | [GAAdjustIAR / GAAdjustIAL / GAAdjustEAR / GAAdjustEAL / GAAdjustIBR / GAAdjustIBL / GAAdjustEBR / GAAdjustEBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P093-47 | 028 109 453 | [GALocknutIAR / GALocknutIAL / GALocknutEAR / GALocknutEAL / GALocknutIBR / GALocknutIBL / GALocknutEBR / GALocknutEBL. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P093-56 | 039 109 601 G | [GAValveIAR / GAValveIAL / GAValveIBR / GAValveIBL. GA 2.0 valve gear, image study. See cad/ga for sources and estimates. See cad/ga/cycle-check.json for inlet lift and piston clearance in the trial cycle.](../cad/ga/GA20.step) | Study |
| P094-03 | 039 109 611 L | [GAValveEAR / GAValveEAL / GAValveEBR / GAValveEBL. GA 2.0 valve gear, image study. See cad/ga for sources and estimates. See cad/ga/cycle-check.json for exhaust lift and piston clearance in the trial cycle.](../cad/ga/GA20.step) | Study |
| P094-05 | 021 109 623 E | [GASpringIAR / GASpringIAL / GASpringIBR / GASpringIBL / GASpringEAR / GASpringEAL / GASpringEBR / GASpringEBL. GA 2.0 valve gear, image study. See cad/ga for sources and estimates.](../cad/ga/GA20.step) | Study |
| P094-06 | 021 109 641 B | [GARetainerIAR / GARetainerIAL / GARetainerIBR / GARetainerIBL / GARetainerEAR / GARetainerEAL / GARetainerEBR / GARetainerEBL. GA 2.0 valve gear, image study. See cad/ga for sources and estimates.](../cad/ga/GA20.step) | Study |
| P094-07 | 113 109 651 A | [GALock1IAR / GALock1IAL / GALock2IAR / GALock2IAL / GALock1IBR / GALock1IBL / GALock2IBR / GALock2IBL / GALock1EAR / GALock1EAL / GALock2EAR / GALock2EAL / GALock1EBR / GALock1EBL / GALock2EBR / GALock2EBL. GA 2.0 valve gear, image study. See cad/ga for sources and estimates.](../cad/ga/GA20.step) | Study |
| P096-05 | 021 115 107 A | [GAPumpBody / GAPumpTie1 / GAPumpTie2 / GAPumpTie3 / GAPumpTie4. GA 2.0 oil service study. Housing includes the four cover studs. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-07 | 025 115 111 A | [GAPumpFlangeSeal. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-08 | 021 115 115 A | [GAPumpDrive. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-09 | 021 115 123 | [GAPumpIdler. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-10 | 021 115 133 | [GAPumpRing. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-11 | 021 115 139 A | [GAPumpPin / GAPumpLid. GA 2.0 oil service study. Lid includes the idler pin. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-12 | N 012 226 5 | [GAPumpLock1 / GAPumpLock2 / GAPumpLock3 / GAPumpLock4. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-14 | 113 101 175 | [GAPumpNut1 / GAPumpNut2 / GAPumpNut3 / GAPumpNut4. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-17 | 021 115 167 | [GAPumpSleeve. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-18 | 021 115 175 | [GASumpRim / GASumpScreen / GASumpNeck. GA 2.0 oil service study. Three-piece study. Gauze is a continuous envelope. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-19 | 021 115 181 | [GASumpLid. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-20 | 021 198 031 B | [GASumpUpper / GASumpLower. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-21 | N 013 805 1 | [GASumpSeal. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-25 |  | [GASumpCap. GA 2.0 oil service study. M8 cap nut. No confirmed number for GA. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-27 | 021 115 351 A | [GAFilterCan / GAFilterBase / GAFilterSeal. GA 2.0 oil service study. OC 28 replacement envelope. No media or bypass internals. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-28 | 021 115 353 A | [GAFilterHead. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-29 | 021 115 359 A | [GAFilterGasket. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-30 | 311 115 411 | [GAOilControlPiston. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-33 | 021 115 411 | [GAOilReliefPiston. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-40 | 021 115 421 B | [GAOilControlSpring. GA 2.0 oil service study. B spring is provisional. Verify revision and rate. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-46 | 021 115 421 A | [GAOilReliefSpring. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-53 | N 013 829 3 | [GAOilControlSeal. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-55 | N 013 845 2 | [GAOilReliefSeal. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-61 | 021 115 431 | [GAOilControlPlug. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P096-63 | PCG 115 431 A | [GAOilReliefPlug. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P097-07 | 039 919 268 | [GATempProbe / GATempTerminal. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P097-13 | 900 123 007 30 | [GATempRing. GA 2.0 oil service study. Verify fit and applicability. See cad/ga for sources and assumptions.](../cad/ga/GA20.step) | Study |
| P099-04 | 021 115 137 | [VentRing. Inlet sealing ring. Verify section and groove. See cad/ga/BreatherPad.step for GAPadRing. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-05 | PCG 115 311 00 | [VentCap, VentSeat. Cap and sealing insert on the replacement filler study. Verify ribs, retention and liner. Intersects throttle and plenum in FillerFit. See cad/ga/BreatherPad.step for GAPadCap, GAPadSeat. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-13 | 021 115 317 A | [VentNeck. Upper oil inlet 021 115 317 A. Replacement envelope only. Intersects throttle and plenum in FillerFit. See cad/ga/BreatherPad.step for GAPadNeck. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-15 | 111 605 289 A | [VentWasher. M6 lug washer. Check OD and gauge. See cad/ga/BreatherPad.step for GAPadWasher. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-17 | N 012 226 5 | [VentLock. Split spring washer B6. Flattened trial. See cad/ga/BreatherPad.step for GAPadLock. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-19 | 900 076 010 02 | [VentNut. M6 securing nut. Smooth bore. See cad/ga/BreatherPad.step for GAPadNut. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-26 | 022 115 451 B | [VentBox, VentBaffle. GA to 016000 breather box. Intake overlap in FillerFit. Baffle is illustrative. See cad/ga/BreatherPad.step for GAPadBox, GAPadBaffle. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-35 | 022 115 475 | [VentGasket. Sealing ring at the PCV shoulder. Verify installed stack. See cad/ga/BreatherPad.step for GAPadGasket. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-41 | 021 115 487 | [VentCork. 105 x 62 x 3 mm cork. Both halves contact the ring. Verify compressed section and inside cutout. See cad/ga/BreatherPad.step for GAPadCork. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-44 | 021 115 489 | [VentBail. Retaining wire. Verify pivot holes, bends and preload. See cad/ga/BreatherPad.step for GAPadBail. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-47 | 022 115 542 | [VentPCV, VentPoppet, VentSpring. PCV shell, plunger and spring share the valve reference. Uncalibrated. Intake overlap in FillerFit. See cad/ga/BreatherPad.step for GAPadPCV, GAPadPoppet, GAPadSpring. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-52 | 022 115 544 | [VentRetainer. Knurled PCV collar. Thread omitted. See cad/ga/BreatherPad.step for GAPadRetainer. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P099-63 | N 020 290 1 | [VentHose. 10 inch PCV run, schematic intake end. Verify both port locations. Intake conflict in FillerFit. See cad/ga/BreatherIntake.step for GABreathePCV. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/OilFiller.step) | Study |
| P102-03 | 021 117 021 B | [CoolTube1 / CoolFin1 / CoolTube2 / CoolFin2 / CoolTube3 / CoolFin3 / CoolTube4 / CoolFin4 / CoolTube5 / CoolFin5 / CoolTube6 / CoolFin6 / CoolTube7 / CoolFin7 / CoolTube8 / CoolFin8 / CoolTube9 / CoolFoot / CoolBack / CoolWrap / CoolFoam1 / CoolFoam2. Uninstalled cooler study. Trial core envelope intersects C05 and R01. See cad/ga.](../cad/ga/Cooler.step) | Study |
| P102-04 | 021 117 151 A | [CoolSeal1 / CoolSeal2. Uninstalled cooler study. Trial core envelope intersects C05 and R01. See cad/ga.](../cad/ga/Cooler.step) | Study |
| P104-09 | 021 119 031 AD | [GAFanWheel / GAFanPulley / GAFanRivet1 / GAFanRivet2 / GAFanRivet3 / GAFanRivet4. GA trial only. The catalog range names EC. GA number and EC fit unconfirmed.](../cad/ga/Cooling.step) | Study |
| P104-16 | 021 119 119 | [GAFanHub. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-17 | 021 119 121 | [GAFanSpacer. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-18 | 021 119 125 A | [GAFanSeal. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-19 | N 014 326 1 | [GAFanCenter. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-26 | N 010 246 4 | [GAFanBolt1 / GAFanBolt2 / GAFanBolt3. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-33 | N 012 241 11 | [GAFanLock1 / GAFanLock2 / GAFanLock3. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-43 | 021 119 131 | [GAFanPlate. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P104-47 | 021 119 199 D | [GAAirInlet / GAAirOutlet. GA trial only. The catalog range names EC. GA number and EC fit unconfirmed. See cad/ga/HeaterFlow.step for FlowReturn, FlowHousing. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/Cooling.step) | Study |
| P105-01 | N 012 226 5 | [GAAirLock1 / GAAirLock2 / GAAirLock3 / GAAirLock4 / GAAirLock5 / GAAirLock6 / GAAirLock7 / GAAirLock8. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P105-03 | N 010 719 2 | [GAAirScrew1 / GAAirScrew2 / GAAirScrew3 / GAAirScrew4 / GAAirScrew5 / GAAirScrew6 / GAAirScrew7 / GAAirScrew8. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P105-05 | 021 119 233 A | [GAAirLid. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P107-06 | 039 119 299 A | [GATinR. GA air cooling study. Geometry and installation unverified. See cad/ga/PlugSeats.step for GASeatTinR. Inclined plug comparison in PlugReview.FCStd. Verify on car. See cad/ga/BankCooling.step for GAPathTinR. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/Cooling.step) | Study |
| P107-28 | 039 119 300 | [GATinL. Early GA through GA0 016 000. Pressing and plug centers unverified. See cad/ga/PlugSeats.step for GASeatTinL. Inclined plug comparison in PlugReview.FCStd. Verify on car. See cad/ga/BankCooling.step for GAPathTinL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/Cooling.step) | Study |
| P111-02 | 022 119 155 | [GAStatSupport. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-05 | 021 119 159 A | [GAStatBody. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-12 | 900 075 078 02 | [GAStatFix. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-16 | N 011 654 2 | [GAStatWasher. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-22 | 021 119 187 | [GAFlapBushL / GAFlapBushR. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-23 | 021 119 309 | [GAFlapGuide. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-25 | 021 119 711 | [GAFlapRod. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-28 | 900 075 116 02 | [GAFlapBolt. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-30 | 900 025 002 02 | [GAFlapWasher. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-34 | 021 119 725 | [GAFlapNut. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-36 | 021 119 729 A | [GAFlapClipL / GAFlapClipR. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-42 | 021 119 751 | [GAStatWire. GA air cooling study. Geometry and installation unverified. See cad/ga/BoxCable.step for GAFormStatWire. Pulley location is provisional. Confirm on an original GA case.](../cad/ga/Cooling.step) | Study |
| P111-43 | 070 119 765 | [GAStatUnion. GA air cooling study. Geometry and installation unverified.](../cad/ga/Cooling.step) | Study |
| P111-47 | 021 119 769 A | [GAStatWheel. GA air cooling study. Geometry and installation unverified. See cad/ga/BoxCable.step for GAFormStatWheel. Pulley location is provisional. Confirm on an original GA case.](../cad/ga/Cooling.step) | Study |
| P111-48 | 271 821 767 | [GAStatBolt. GA air cooling study. Geometry and installation unverified. See cad/ga/BoxCable.step for GAFormStatBolt. Pulley location is provisional. Confirm on an original GA case.](../cad/ga/Cooling.step) | Study |
| P111-50 | 021 119 955 | [GAStatSeal. GA air cooling study. Geometry and installation unverified. See cad/ga/BoxCable.step for GAFormStatSeal. Pulley location is provisional. Confirm on an original GA case.](../cad/ga/Cooling.step) | Study |
| P115-44 | 039 129 607 A | [BoxCover, BoxPan, BoxBand1, BoxBand2, BoxClipFI, BoxClipFO, BoxClipAI, BoxClipAO. GA housing through GA 016000. Stamped cover profile from photos. Lower tray, clips, bands and inlet estimated. Trial 10 degree rotation.](../cad/ga/AirBox.step) | Study |
| P115-60 | 039 129 620 A | [BoxSeal, BoxPaper. C 2290 replacement envelope 216 x 215 x 46 mm. Pleat count and frame section estimated.](../cad/ga/AirBox.step) | Study |
| P116-43 | 039 129 691 | [BoxBoot. 40 mm throttle coupling. Shoulder and diameters provisional.](../cad/ga/AirBox.step) | Study |
| P116-45 | 022 129 961 | [FlashBase, FlashMesh, FlashTop. Three-way head breather junction on plate 116-05. Perforations represent the internal screen. Confirm original part.](../cad/ga/VaporControl.step) | Study |
| P117-04 | N 020 281 1 | [VacLine12. 7 x 2.5 mm hose stock reference for the 24 inch sensor line. Verify stock and application. See cad/ga/BankFuel.step for GAPathSignal. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/VacuumLines.step) | Study |
| P117-08 | N 020 290 1 | [VaporLine1, VaporLine2, VaporLine4, VaporLine5, VaporLine6. 12 x 3.3 mm stock reference. Late 1974 vacuum diagram runs 1, 2 and 4-6. Free-end layout only.](../cad/ga/VaporControl.step) | Study |
| P121-08 | 039 129 707 | [InFlangeL, InFlangeR. Three-stud gasket on the existing GA head. Outline and 5 mm section provisional.](../cad/ga/Induction.step) | Study |
| P121-17 | 039 129 881 A | [AuxGASpring, AuxGAHookF, AuxGAHookA. 102 mm catalog spring. Wire section, hook form, pitch, eye spacing and load unverified.](../cad/ga/AirControls.step) | Study |
| P121-30 | 111 129 921 | [AuxGAPin. Lever trunnion. Check bore and attachment.](../cad/ga/AirControls.step) | Study |
| P121-42 | PCG 133 030 A | [DRegCup, DRegCap, DRegTail, DRegInlet, DRegAdjust, DRegLock. Pressure regulator, external pressing, ports and adjuster. Proportioned from a DS 11194 replacement. No pressure calibration.](../cad/ga/Injection.step) | Study |
| P122-12 | 039 133 073 | [TBSeal. Trial base gasket. Confirm outline and thickness on a GA part.](../cad/ga/Throttle.step) | Study |
| P122-29 | 039 133 201 B | [InRunnerL, InRunnerR. GA paired runners. Nominal 39.7 mm OD and trial 36 mm bore. Check the port pitch, bend and injector angles.](../cad/ga/Induction.step) | Study |
| P122-31 | 039 133 241 | [InBootAL, InBootFL, InBootFR, InBootAR. Four inlet sleeves. Trial 39.84 mm ID. Engagement and clamp locations need measurement.](../cad/ga/Induction.step) | Study |
| P122-35 | 311 133 261 A | [JetSeatLF, JetSeatLA, JetSeatRF, JetSeatRA. Inner seat, nominal 8.5 x 13.6 x 5.1 mm from a replacement listing. Compression unknown.](../cad/ga/Injection.step) | Study |
| P122-44 | 311 133 263 | [JetCushionLF, JetCushionLA, JetCushionRF, JetCushionRA. Outer cushion, 32 x 8 mm envelope from VW Classic Parts. ID and section estimated.](../cad/ga/Injection.step) | Study |
| P122-46 | 022 133 271 | [InPlateAL, InPlateFL, InPlateFR, InPlateAR. Four injector retainers. Ear offset and curled flange estimated.](../cad/ga/Induction.step) | Study |
| P122-49 | N 012 226 5 | [InLockAL, InLockFL, InLockFR, InLockAR. B6 spring washers. Split section simplified.](../cad/ga/Induction.step) | Study |
| P122-51 | 900 076 010 02 | [InNutAL, InNutFL, InNutFR, InNutAR. M6 injector nuts. Smooth bore, threads omitted.](../cad/ga/Induction.step) | Study |
| P122-58 | 311 133 307 | [DRegNut. Axial stem retaining nut. Thread and wrench size are estimates.](../cad/ga/Injection.step) | Study |
| P122-60 | 311 133 309 | [DRegInsulator. Insulator under the regulator. Profile and thickness need a sample.](../cad/ga/Injection.step) | Study |
| P122-62 | 022 133 315 B | [DJetRailL. Left distributor with test port, two injector branches and raised end. Bench study only. Pitch, bend and bore dimensions provisional. See cad/ga/FuelLoop.step for GasRailL. Revised pose in InductionDrive.FCStd. Check on car.](../cad/ga/FuelRails.step) | Study |
| P123-01 | N 090 196 1 | [DJetPlug and DJetSeal. M4 x 8 test port plug and separate sealing ring. Thread envelope only. Ring dimensions unverified.](../cad/ga/FuelRails.step) | Study |
| P123-05 | 022 133 321 B | [DJetRailR. Right two-branch distributor without a pressure port. Bench study only. Pitch, bend and bore dimensions provisional. See cad/ga/FuelLoop.step for GasRailR. Revised pose in InductionDrive.FCStd. Check on car.](../cad/ga/FuelRails.step) | Study |
| P123-16 | 039 906 031 | [JetCanLF, JetSocketLF, JetInletLF, JetPin1LF, JetPin2LF, JetCanLA, JetSocketLA, JetInletLA, JetPin1LA, JetPin2LA, JetCanRF, JetSocketRF, JetInletRF, JetPin1RF, JetPin2RF, JetCanRA, JetSocketRA, JetInletRA, JetPin1RA, JetPin2RA. Four GA green-top injectors. External case, connector, terminals and inlet share the injector number. No metering internals.](../cad/ga/Injection.step) | Study |
| P123-48 | 022 906 045 | [AuxGACup, AuxGAUpper, AuxGASlide, AuxGABend. Auxiliary regulator from D-Jet sectional drawing. No thermal or electrical calibration. See cad/ga/BreatherIntake.step for GABreatheCup, GABreatheUpper, GABreatheSlide, GABreatheBend. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/AirControls.step) | Study |
| P124-16 | 039 906 111 A | [TBSwitch. GA throttle switch. External outline and socket only.](../cad/ga/Throttle.step) | Study |
| P124-23 | PCG 906 171 B | [AuxGAValve, AuxGAPlug. External cold start valve, estimated flange, plug and nozzle. No metering internals.](../cad/ga/AirControls.step) | Study |
| P124-50 | N 020 281 1 | [GasElbowLF, GasElbowLA, GasElbowRF, GasElbowRA, GasBridge, GasToReg. 7 x 2.5 fuel hose. Four 76.2 mm injector elbows, 863.6 mm crossover, estimated regulator connection and separate cold-start feed. See cad/ga/AirControls.step for GasStart. Revised pose in InductionDrive.FCStd. Check on car. See cad/ga/BankFuel.step for GAPathGasBridge, GAPathGasToReg, GAPathGasStart. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/FuelLoop.step) | Study |
| P124-54 | N 020 290 1 | [AuxGAAirIn, AuxGAAirOut. Late 1974 trial. 12 x 3.3 hoses at 254 and 304.8 mm including engagement. See cad/ga/BreatherIntake.step for GABreatheFeed, GABreatheBypass. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/AirControls.step) | Study |
| P126-19 | 039 133 055 D | [InPlenum. GA 006766 to 016000 air distributor. Hollow shell with four outlets. The original regulator hose crossed this part. Verify engine number. See cad/ga/AirControls.step for AuxGADistributor. Revised pose in InductionDrive.FCStd. Check on car. See cad/ga/VacuumLines.step for VacPlenum. Alternate late 1974 vacuum routing. Verify hose stock and port locations. See cad/ga/BreatherIntake.step for GABreatheBox. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine. See cad/ga/BankIntake.step for GAOffsetBox. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine.](../cad/ga/Induction.step) | Study |
| P126-38 | 039 133 062 B | [TBHousing, TBScrewL, TBScrewR, TBDisc, TBSpindle, TBLever, TBCoil. GA 006766 to 016000 throttle assembly. Nominal 45 mm butterfly. Components share the assembly number. Verify casting and engine number. See cad/ga/VacuumLines.step for VacNeck. Alternate late 1974 vacuum routing. Verify hose stock and port locations.](../cad/ga/Throttle.step) | Study |
| P127-08 | 039 133 551 | [OverInlet, OverEnd, OverSeat, OverGuide, OverMembrane, OverPerch, OverSpring, OverWasher, OverCan, OverStem, OverLock. Three-port GA overrun valve. Spring, adjuster, diaphragm and poppet are illustrative. See cad/ga/VacuumLines.step for VacLine13, VacLine14, VacLine15. Alternate late 1974 vacuum routing. Verify hose stock and port locations.](../cad/ga/VacuumUnits.step) | Study |
| P127-21 | N 020 353 5 | [VacLine10. 3.5 mm advance vent. Open end follows the late 1974 chart. See cad/ga/BreatherIntake.step for GABreatheVent. Fan-end trial in BreatherFit.FCStd. Verify on a GA engine.](../cad/ga/VacuumLines.step) | Study |
| P132-02 | 039 199 221 | [MountBracketL. Side-shift engine support. Image reference only. Case position and fit unresolved. RegBracketL. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-04 | 039 199 222 | [MountBracketR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegBracketR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-06 | 039 199 231 | [MountRubberL / MountRubberR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegRubberL / RegRubberR. Alternative fit study in cad/ga/Datums.step. Body registration unverified. SupportLowerL, SupportCoreL, SupportUpperL, SupportLowerR, SupportCoreR, SupportUpperR. Updated detail in cad/ga/SupportDetails.step. Both support sets in cad/ga/PowerSupports.step. Image reference CAD.](../cad/ga/Carrier.step) | Study |
| P132-09 | N 014 329 1 | [MountCaseBolt1L / MountCaseBolt2L / MountCaseBolt1R / MountCaseBolt2R. Side-shift engine support. Image reference only. Case position and fit unresolved. RegCaseBolt1L / RegCaseBolt2L / RegCaseBolt1R / RegCaseBolt2R. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-12 | N 011 008 8 | [MountUpperL / MountUpperR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegUpperL / RegUpperR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-14 | N 012 228 3 | [MountSpringL / MountSpringR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegSpringL / RegSpringR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-16 | 311 101 463 | [MountLowerL / MountLowerR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegLowerL / RegLowerR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-19 | 914 375 161 05 | [MountBar. Side-shift engine support. Image reference only. Case position and fit unresolved. RegBar. Alternative fit study in cad/ga/Datums.step. Body registration unverified. SupportBar. Updated detail in cad/ga/SupportDetails.step. Both support sets in cad/ga/PowerSupports.step. Image reference CAD.](../cad/ga/Carrier.step) | Study |
| P132-22 | 914 375 181 00 | [MountBaseL / MountBaseR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegBaseL / RegBaseR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-36 | N 010 472 4 | [MountPinL / MountPinR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegPinL / RegPinR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-40 | 900 025 008 02 | [MountRingL / MountRingR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegRingL / RegRingR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-48 | N 021 195 1 | [MountNutL / MountNutR. Side-shift engine support. Image reference only. Case position and fit unresolved. RegNutL / RegNutR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-51 | 900 075 085 02 | [MountFix1L / MountFix2L / MountFix1R / MountFix2R. Side-shift engine support. Image reference only. Case position and fit unresolved. RegFix1L / RegFix2L / RegFix1R / RegFix2R. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-57 | 914 375 162 00 | [MountPad1L / MountPad2L / MountPad1R / MountPad2R. Side-shift engine support. Image reference only. Case position and fit unresolved. RegPad1L / RegPad2L / RegPad1R / RegPad2R. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P132-59 | 900 910 022 02 | [MountLock1L / MountLock2L / MountLock1R / MountLock2R. Side-shift engine support. Image reference only. Case position and fit unresolved. RegLock1L / RegLock2L / RegLock1R / RegLock2R. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/ga/Carrier.step) | Study |
| P139-57 | 039 101 301 C | [GABarrelAR / GABarrelAL / GABarrelBR / GABarrelBL. GA 2.0 image study. Kit and set numbers identify the parent only. See cad/ga for assumptions and variant limits. See cad/ga/BankCylinders.step for GAOffsetBarrelLF, GAOffsetBarrelRF, GAOffsetBarrelLA, GAOffsetBarrelRA. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine.](../cad/ga/GA20.step) | Study |
| P141-62 |  | [GACamBearing1R / GACamBearing1L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P142-03 |  | [GACamBearing2R / GACamBearing2L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P142-07 |  | [GACamBearing3L. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P142-11 |  | [GACamBearing3R. GA 2.0 static valve drive study. Fit and applicability need physical verification. See cad/ga for sources and limitations.](../cad/ga/GA20.step) | Study |
| P148-02 | 914 201 010 12 | [FuelCell. Pressed steel tank with steering recess and pinch seam. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-05 | 914 201 151 10 | [FuelBufferL. Slotted side buffer L. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-07 | 914 201 152 10 | [FuelBufferR. Slotted side buffer R. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-09 | 914 201 031 10 | [FuelBand. Centre restraining strap and end tabs. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-13 | 914 201 305 10 | [FuelBridge. Strap bridge over tank joint. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-15 | 900 027 014 01 | [FuelLock1, FuelLock2. B6 split ring. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-21 | 900 076 010 02 | [FuelNut. M6 strap nut. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-27 | N 010 212 14 | [FuelTension. M6 x 12 strap screw. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-33 | 914 201 041 10 | [PipeReturnTube. Return tube. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-36 | 914 201 043 10 | [PipeFeedTube. Feed tube. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-39 | 111 209 147 A | [PipeStrainer. Feed strainer and seating sleeve. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-42 | 914 201 147 10 | [PipeFeedSeal. Feed seal. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-45 | 914 201 153 10 | [PipeFeedUnion. Feed union. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-48 | 311 201 235 A | [PipeReturnSeal. Return seal. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-49 | 311 201 231 A | [PipeReturnUnion. Return union. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P148-57 | 914 201 893 10 | [FuelFlangeSeal. Eight-hole filler neck gasket. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P148-60 | 914 201 083 10 | [FuelExpansion. Expansion reservoir and recessed filler neck. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-04 | 914 201 207 10 | [FuelCap. Fluted fuel cap. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-09 | 914 201 227 10 | [FuelCapSeal. Fuel cap sealing ring. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-12 | N 014 741 1 | [FuelFillerFix1, FuelFillerFix2, FuelFillerFix3, FuelFillerFix4, FuelFillerFix5, FuelFillerFix6, FuelFillerFix7, FuelFillerFix8. Filler M5 x 15 screw. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-17 | 900 025 003 02 | [FuelFillerWasher1, FuelFillerWasher2, FuelFillerWasher3, FuelFillerWasher4, FuelFillerWasher5, FuelFillerWasher6, FuelFillerWasher7, FuelFillerWasher8. Filler 5.3 washer. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-20 | 900 075 057 02 | [FuelStayBolt. Expansion tank M6 x 16 screw. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-26 | 900 027 014 01 | [FuelStayLock. Expansion tank B6 split ring. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P149-62 | 1H0 201 801 C | [VaporDrum, VaporBase, VaporLid, VaporPadIn, VaporPadOut, VaporBed. Replacement canister section. Verify original 1974 canister, bracket and port orientation.](../cad/ga/VaporControl.step) | Study |
| P150-09 | N 020 361 2 | [VaporLine3. 4 x 2.5 mm stock reference. 4 inch local vapor line from the late 1974 chart. Reconcile with PET hose lengths.](../cad/ga/VaporControl.step) | Study |
| P152-04 |  | [LoopFeed. 390 mm feed cut from 9 x 15 stock (P152-02). US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P152-10 |  | [LoopReturn. 440 mm return cut from 7 x 12 stock (P152-06). US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P152-15 | 914 356 062 01 | [TunnelFeed. Feed pipe through center tunnel. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P152-24 | 914 356 063 00 | [TunnelReturn. Return pipe through center tunnel. US 1974 image and catalog study. Confirm dimensions and fit on the car. cad/ga/RearConnections.step includes RouteTunnel. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints.](../cad/ga/FrontCircuits.step) | Study |
| P152-37 |  | [RouteTee. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints.](../cad/ga/RearConnections.step) | Study |
| P152-38 |  | [FuelRearDelivery. Image reference CAD. PET hose cut length in the installed trial. Verify connections.](../cad/ga/GAExhaust.step) | Study |
| P152-40 |  | [RouteBranch. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints.](../cad/ga/RearConnections.step) | Study |
| P152-47 | 914 356 525 00 | [FuelRearIntake. Image reference CAD. Trial moulded inlet route from 10 mm tunnel line. Verify hose profile.](../cad/ga/GAExhaust.step) | Study |
| P152-50 | 311 133 511 D | [FuelRearBowl, FuelRearCap, FuelRearCrimp. Image reference CAD. MAHLE KL 11 replacement envelope. Original PET casing differs. Filter media omitted.](../cad/ga/GAExhaust.step) | Study |
| P152-57 |  | [FuelRearSuction. Image reference CAD. PET hose cut length in the installed trial. Verify connections.](../cad/ga/GAExhaust.step) | Study |
| P152-61 | 022 133 525 A | [FuelRearTee. Image reference CAD. Return tee with open ends for future engine and return pipes.](../cad/ga/GAExhaust.step) | Study |
| P153-06 |  | [FuelRearBypass. Image reference CAD. PET hose cut length in the installed trial. Verify connections.](../cad/ga/GAExhaust.step) | Study |
| P153-13 | 311 906 091 D | [PumpCan, PumpPortS, PumpPortD, PumpPortR, PumpHead, PumpPlug. Image reference CAD. GA three-port pump installation study. Verify port order, mount centres and orientation.](../cad/ga/EngineServices.step) | Study |
| P153-19 |  | [RoutePressure. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints. See cad/ga/FuelLoop.step for GasPressure. Revised pose in InductionDrive.FCStd. Check on car.](../cad/ga/RearConnections.step) | Study |
| P153-31 |  | [RouteRail. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints. PET cut length 210 mm. See cad/ga/FuelLoop.step for GasDelivery. Revised pose in InductionDrive.FCStd. Check on car. See cad/ga/BankFuel.step for GAPathGasDelivery. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/RearConnections.step) | Study |
| P153-35 | 914 356 528 01 | [RouteReturn. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints.](../cad/ga/RearConnections.step) | Study |
| P153-43 |  | [RouteRegulator. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints. PET cut length 820 mm. See cad/ga/FuelLoop.step for GasReturn. Revised pose in InductionDrive.FCStd. Check on car. See cad/ga/PlugSeats.step for GASeatReturn. Inclined plug comparison in PlugReview.FCStd. Verify on car.](../cad/ga/RearConnections.step) | Study |
| P153-46 |  | [RouteBootPressure, RouteBootReturn. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints.](../cad/ga/RearConnections.step) | Study |
| P153-53 | 999 512 055 02 | [ClipDBand, ClipDScrew, ClipDPlate, ClipRBand, ClipRScrew, ClipRPlate, ClipRailBand, ClipRailScrew, ClipRailPlate, ClipRegBand, ClipRegScrew, ClipRegPlate. Image reference CAD. Four S12/9 clips with slotted screws and plates. Fitting locations provisional. See cad/ga/FuelLoop.step for GasBand, GasPlate, GasScrew. Revised pose in InductionDrive.FCStd. Check on car.](../cad/ga/PumpHardware.step) | Study |
| P153-61 | 914 356 201 00 | [SleeveReturn. Photo-based rear firewall sleeve for 8 mm return. GA trial only. Verify hole, barrel, flange and application.](../cad/ga/FrontCircuits.step) | Study |
| P153-62 | 914 356 202 00 | [SleeveFeed. Photo-based rear firewall sleeve for 10 mm feed. GA trial only. Verify hole, barrel, flange and application.](../cad/ga/FrontCircuits.step) | Study |
| P154-32 |  | [PumpBand1, PumpBand2. Image reference CAD. GA three-port pump installation study. Verify port order, mount centres and orientation.](../cad/ga/EngineServices.step) | Study |
| P154-33 | 900 014 096 02 | [StrapScrew1, StrapScrew2. Image reference CAD. M5 x 35, one per model strap. PET lists one screw, verify the two-strap installation.](../cad/ga/PumpHardware.step) | Study |
| P154-35 | 900 198 001 02 | [StrapSquare1, StrapSquare2. Image reference CAD. M5 square nut per strap. PET lists one nut, verify the count on the car.](../cad/ga/PumpHardware.step) | Study |
| P154-37 | 901 501 864 00 | [PumpBuffer1, PumpBuffer2. Image reference CAD. GA three-port pump installation study. Verify port order, mount centres and orientation. cad/ga/PumpHardware.step includes StrapBuffer1, StrapBuffer2. Image reference CAD. Stud length revised for the washer and lock. Verify lower projection.](../cad/ga/EngineServices.step) | Study |
| P154-38 | 900 076 010 02 | [PumpNut1, PumpNut2. Image reference CAD. GA three-port pump installation study. Verify port order, mount centres and orientation. cad/ga/PumpHardware.step includes StrapNut1, StrapNut2. Image reference CAD. Lower nut position revised for lock and washer stack.](../cad/ga/EngineServices.step) | Study |
| P154-42 | 900 027 014 01 | [StrapLock1, StrapLock2. Image reference CAD. B6 split rings on lower pump hangers. Thickness estimated.](../cad/ga/PumpHardware.step) | Study |
| P154-48 | N 011 524 7 | [StrapWasher1, StrapWasher2. Image reference CAD. 6.4 mm bore on lower pump hangers. Check OD and thickness.](../cad/ga/PumpHardware.step) | Study |
| P154-52 | 900 027 014 01 | [PumpLock1, PumpLock2. Image reference CAD. GA three-port pump installation study. Verify port order, mount centres and orientation.](../cad/ga/EngineServices.step) | Study |
| P154-58 | 900 076 010 02 | [PumpTopNut1, PumpTopNut2. Image reference CAD. GA three-port pump installation study. Verify port order, mount centres and orientation.](../cad/ga/EngineServices.step) | Study |
| P161-08 | 039 251 067 | [HungBrace. Image reference CAD. Bracket B. Inside span 488.95 mm at M8 studs. Verify upper pitch, rib and axial station. Prior comparison in cad/ga/RearConnections.step includes BraceTrial. Image reference CAD. Comparison only. The bracket conflicts with ForkCover and is excluded from ConnectedDrive.](../cad/ga/HungExhaust.step) | Study |
| P161-13 | N 011 670 1 | [JointWasherL1, JointWasherL2, JointWasherL3, JointWasherR1, JointWasherR2, JointWasherR3. Image reference CAD. GA three-bolt joints. Pattern and hardware placement estimated. cad/ga/RearConnections.step includes BraceWasherL3, BraceWasherR1. Image reference CAD. Comparison only. The bracket conflicts with ForkCover and is excluded from ConnectedDrive. cad/ga/HungExhaust.step includes HungRingL, HungRingR, HungJointWasherL1, HungJointWasherL2, HungJointWasherL3, HungJointWasherR1, HungJointWasherR2, HungJointWasherR3. Image reference CAD. Revised GA flange registration. Check X position and hook clearance.](../cad/ga/GAExhaust.step) | Study |
| P161-15 | 311 101 463 | [JointNutL1, JointNutL2, JointNutL3, JointNutR1, JointNutR2, JointNutR3. Image reference CAD. GA three-bolt joints. Pattern and hardware placement estimated. cad/ga/RearConnections.step includes BraceNutL3, BraceNutR1. Image reference CAD. Comparison only. The bracket conflicts with ForkCover and is excluded from ConnectedDrive. cad/ga/HungExhaust.step includes HungLockL, HungLockR, HungJointNutL1, HungJointNutL2, HungJointNutL3, HungJointNutR1, HungJointNutR2, HungJointNutR3. Image reference CAD. Revised GA flange registration. Check X position and hook clearance.](../cad/ga/GAExhaust.step) | Study |
| P161-29 | PCG 251 051 D | [SilencerFlangeL, SilencerPortL1, SilencerPortL2, SilencerFlangeR, SilencerPortR1, SilencerPortR2, SilencerCan, SilencerLip, SilencerBend. Image reference CAD. GA transverse exterior and inlet tubes. No internal baffles or hanger. cad/ga/HungExhaust.step includes HungSilencerFlangeL, HungSilencerPortL1, HungSilencerPortL2, HungSilencerFlangeR, HungSilencerPortR1, HungSilencerPortR2. Image reference CAD. Revised GA flange registration. Check X position and hook clearance.](../cad/ga/GAExhaust.step) | Study |
| P161-41 | 000 071 347 | [SilencerTip. Image reference CAD. Trial tip based on 48 mm Dansk outlet. Verify accessory fit.](../cad/ga/GAExhaust.step) | Study |
| P161-42 | N 014 463 2 | [JointStudL1, JointStudL2, JointStudL3, JointStudR1, JointStudR2, JointStudR3. Image reference CAD. GA three-bolt joints. Pattern and hardware placement estimated. cad/ga/HungExhaust.step includes HungJointStudL1, HungJointStudL2, HungJointStudL3, HungJointStudR1, HungJointStudR2, HungJointStudR3. Image reference CAD. Revised GA flange registration. Check X position and hook clearance.](../cad/ga/GAExhaust.step) | Study |
| P162-47 | 039 251 261 | [HXGasketL, HXGasketR. Image reference CAD. GA three-bolt joints. Pattern and hardware placement estimated. cad/ga/HungExhaust.step includes HungHXGasketL, HungHXGasketR. Image reference CAD. Revised GA flange registration. Check X position and hook clearance.](../cad/ga/GAExhaust.step) | Study |
| P167-20 | 039 256 091 | [HXPipeAL, HXEarAL, HXPipeBL, HXEarBL, HXUpperL, HXLowerL, HXEndL, HXFrontL, HXRearL. Image reference CAD. GA twin pipes and split jacket. Verify against an original exchanger. cad/ga/HungExhaust.step includes HungHXPipeAL, HungHXPipeBL, HungHXRearL. Image reference CAD. Revised GA flange registration. Check X position and hook clearance. See cad/ga/HeaterFlow.step for FlowPlateL. Revised heater path in FlowDrive.FCStd. Verify on car. See cad/ga/BankExhaust.step for GAOffsetHXPipeAL, GAOffsetHXPipeBL, GAOffsetHXUpperL. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine.](../cad/ga/GAExhaust.step) | Study |
| P167-30 | 039 256 092 | [HXPipeAR, HXEarAR, HXPipeBR, HXEarBR, HXUpperR, HXLowerR, HXEndR, HXFrontR, HXRearR. Image reference CAD. GA twin pipes and split jacket. Verify against an original exchanger. cad/ga/HungExhaust.step includes HungHXPipeAR, HungHXPipeBR, HungHXRearR. Image reference CAD. Revised GA flange registration. Check X position and hook clearance. See cad/ga/HeaterFlow.step for FlowPlateR. Revised heater path in FlowDrive.FCStd. Verify on car. See cad/ga/BankExhaust.step for GAOffsetHXPipeAR, GAOffsetHXPipeBR, GAOffsetHXUpperR. BankFit.FCStd uses a provisional 50 mm stagger and 124.5 mm pitch. Confirm on a GA engine.](../cad/ga/GAExhaust.step) | Study |
| P167-43 | 022 256 121 | [HXElbowL, HXElbowR. Image reference CAD. Trial outlet covers to control boxes. Check elbow position and flange fit.](../cad/ga/GAExhaust.step) | Study |
| P167-50 | 022 256 205 B | [HeatBoxL, HeatCapL, HeatVaneL. Image reference CAD. Check neck axes, flap travel and connections to the body.](../cad/ga/EngineServices.step) | Study |
| P167-51 | 022 256 206 B | [HeatBoxR, HeatCapR, HeatVaneR. Image reference CAD. Check neck axes, flap travel and connections to the body.](../cad/ga/EngineServices.step) | Study |
| P168-08 | 039 256 251 | [HXSealAL, HXSealBL, HXSealAR, HXSealBR. Image reference CAD. Sealing rings fitted to the CAD head counterbores. Verify production dimensions.](../cad/ga/GAExhaust.step) | Study |
| P168-26 | 021 256 321 D | [GuideLidR. Numbered right inspection lid through GA 012220. VW 87 x 43 x 15 mm envelope. Porsche orientation per PET. See cad/ga/HeaterFlow.step for FlowLidR. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/HeatGuides.step) | Study |
| P168-36 | 021 256 322 B | [GuideLidL. Numbered left inspection lid through GA 012220. Mirrored estimate from the opposite VW cover. Check engine number. See cad/ga/HeaterFlow.step for FlowLidL. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/HeatGuides.step) | Study |
| P168-46 | 021 256 325 A | [GuideSealR. Right inspection gasket. Flange holes and section estimated. See cad/ga/HeaterFlow.step for FlowSealR. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/HeatGuides.step) | Study |
| P168-49 | 021 256 326 A | [GuideSealL. Left inspection gasket. Flange holes and section estimated. See cad/ga/HeaterFlow.step for FlowSealL. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/HeatGuides.step) | Study |
| P168-52 | N 014 139 5 | [GuideScrew1L, GuideScrew2L, GuideScrew1R, GuideScrew2R. Four AM6 x 12 oval screws. Smooth shanks and estimated countersinks. See cad/ga/HeaterFlow.step for FlowScrew1L, FlowScrew2L, FlowScrew1R, FlowScrew2R. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/HeatGuides.step) | Study |
| P168-54 | 022 256 331 | [AuxPipeL. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry. See cad/ga/HeaterFlow.step for FlowPipeL. Revised heater path in FlowDrive.FCStd. Verify on car. See cad/ga/BankCooling.step for GAPathPipeL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/RearConnections.step) | Study |
| P168-61 | 914 572 153 10 | [HeatDuctL. Image reference CAD. Check neck axes, flap travel and connections to the body.](../cad/ga/EngineServices.step) | Study |
| P168-63 | 022 256 332 | [AuxPipeR, AuxCap. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry. Cap grouped with the pipe pending identification. See cad/ga/HeaterFlow.step for FlowPipeR. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/RearConnections.step) | Study |
| P169-07 | 930 211 622 01 | [HeatDuctR. Image reference CAD. Check neck axes, flap travel and connections to the body.](../cad/ga/EngineServices.step) | Study |
| P169-14 | 022 256 501 A | [GuideDuctL. Left lower air guide. Bench study. BranchFit.FCStd records the earlier conflicts. See cad/ga/HeaterFlow.step for FlowBranchL. Revised heater path in FlowDrive.FCStd. Verify on car. See cad/ga/BankCooling.step for GAPathBranchL. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/HeatGuides.step) | Study |
| P169-15 | 022 256 502 A | [GuideDuctR. Right lower air guide. Bench study. BranchFit.FCStd records the earlier conflicts. See cad/ga/HeaterFlow.step for FlowBranchR. Revised heater path in FlowDrive.FCStd. Verify on car.](../cad/ga/HeatGuides.step) | Study |
| P169-56 | 914 572 011 10 | [AuxScroll, AuxMotor, AuxRotor, AuxSpout. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry.](../cad/ga/RearConnections.step) | Study |
| P169-57 | 914 572 273 10 | [AuxPad. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry.](../cad/ga/RearConnections.step) | Study |
| P169-58 | 999 512 207 02 | [AuxStrap. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry.](../cad/ga/RearConnections.step) | Study |
| P169-60 | PCG 261 235 A | [AuxHose. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry. PET 55 x 460 mm.](../cad/ga/RearConnections.step) | Study |
| P170-01 | 111 501 159 B | [AuxClamp1. Image reference CAD. Single outlet GA blower study. Verify motor, duct and shelf geometry.](../cad/ga/RearConnections.step) | Study |
| P176-02 | 901 116 001 01 | [ClutchRing / ClutchCover / Diaphragm. Pressure ring. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P176-03 | PCG 116 011 05 | [ClutchDisc / Friction1 / Friction2. Rigid driven plate with 24 spline hub. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P178-02 | 901 116 087 11 | [ReleaseGuide. Release bearing guide sleeve. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P178-20 | 901 116 081 11 | [ReleaseBearing. Clutch release bearing with two ears. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P180-36 | 914 301 010 01 | [GearCase. Side shift transaxle case and clutch bell. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P181-02 | 999 113 183 40 | [DriveSealL / DriveSealR. Radial shaft seal 45 x 68 x 10 L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P181-36 | 911 301 221 00 | [GearPlate. Intermediate bearing carrier. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P182-08 | 914 301 311 01 | [DiffCover. Ribbed differential side cover. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P182-18 | 999 090 101 02 | [DiffFastener1 / DiffFastener2 / DiffFastener3 / DiffFastener4 / DiffFastener5 / DiffFastener6 / DiffFastener7 / DiffFastener8 / DiffFastener9 / DiffFastener10. Side cover stud and nut 1. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P184-07 | 914 301 032 00 | [TailCase. Rear cover with forked transmission supports. Static study. Details may share a parent reference. See cad/drive for sources and limits. ForkCover. See cad/ga/Transmission.step for the alternate forward-opening fork. cad/ga/HungExhaust.step includes HungCover. Image reference CAD. Revised cover with cast seats for the muffler hanger. Boss locations estimated from photos.](../cad/drive/Drivetrain.step) | Study |
| P184-24 | 900 061 073 02 | [HungPostL, HungPostR. Image reference CAD. PET 302-05 item 11, M8 x 16. Provisional 12 mm engagement and 130 mm pitch.](../cad/ga/HungExhaust.step) | Study |
| P185-08 | 914 375 058 01 | [HangBaseL / HangBaseR. Upper stop plate with edge relief. Image reference study. Verify original dimensions and installation.](../cad/ga/Transmission.step) | Study |
| P185-11 | 914 375 025 00 | [HangShellL / HangTubeL / HangRubberL / HangShellR / HangTubeR / HangRubberR. Rolled rim and mounting flange. Image reference study. Three components per bonded assembly. SupportHousingL, SupportInsertL, SupportSleeveL, SupportHousingR, SupportInsertR, SupportSleeveR. Updated detail in cad/ga/SupportDetails.step. Both support sets in cad/ga/PowerSupports.step. Image reference CAD.](../cad/ga/Transmission.step) | Study |
| P185-12 | 914 375 237 00 | [HangCupL / HangCupR. Dished lower seat. Image reference study. Verify original dimensions and installation.](../cad/ga/Transmission.step) | Study |
| P185-14 | 900 082 044 02 | [HangBoltL / HangBoltR. M12 x 1.5 x 125 through bolt. Image reference study. Item 38, alternate P185-16 not counted twice.](../cad/ga/Transmission.step) | Study |
| P185-18 | 914 375 239 00 | [HangWasherL / HangWasherR. Washer under through bolt head. Image reference study. Verify original dimensions and installation.](../cad/ga/Transmission.step) | Study |
| P185-19 | N 021 191 5 | [HangNutL / HangNutR. M12 x 1.5 lock nut. Image reference study. Verify original dimensions and installation.](../cad/ga/Transmission.step) | Study |
| P185-21 | 900 075 085 02 | [HangFrontScrewL / HangBackScrewL / HangFrontScrewR / HangBackScrewR. Front M8 x 20 flange screw. Image reference study. Verify original dimensions and installation.](../cad/ga/Transmission.step) | Study |
| P185-23 | 900 025 007 02 | [HangFrontRingL / HangBackRingL / HangFrontRingR / HangBackRingR. Front 8.4 flange washer. Image reference study. Item 42, alternate P185-25 not counted twice.](../cad/ga/Transmission.step) | Study |
| P185-27 | 900 910 022 02 | [HangFrontLockL / HangBackLockL / HangFrontLockR / HangBackLockR. Front Flange lock nut. Image reference study. Verify original dimensions and installation.](../cad/ga/Transmission.step) | Study |
| P187-19 | 016 311 103 | [InputEnd. Transmission input spline and pilot end. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P194-30 | 914 303 127 01 | [ShiftConsole. Recessed side shift bearing bracket. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P194-32 | 900 112 001 50 | [ConsoleSeal. Side shift seal 15 x 24 x 7. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P194-40 | 914 303 129 00 | [ShiftBall. Exterior shift finger and ball. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P197-08 | 914 332 212 00 | [DiffCarrier. Open differential carrier with twelve ring gear holes. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P197-20 | 911 332 207 00 | [DiffCrossPin. Differential cross pin. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P198-07 | 914 332 209 01 | [DriveFlangeL / DriveFlangeR. Differential output flange L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P198-09 | 914 332 261 00 | [DriveWasherL / DriveWasherR. Output flange washer L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P198-10 | 901 332 275 12 | [DriveScrewL / DriveScrewR. Waisted differential flange fastener L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P223-04 | 914 341 013 03 | [CrossTube Tubular carrier with rack pedestals and bored pivot sleeves. Estimated mounting pads.](../cad/axle/FrontAxle.step) | Study |
| P223-40 | 914 341 901 00 | [WishboneL Lower wishbone L. Static model. Check dimensions and application. Includes both pivot bushings by parent reference.](../cad/axle/FrontAxle.step) | Study |
| P223-43 | 914 341 902 00 | [WishboneR Lower wishbone R. Static model. Check dimensions and application. Includes both pivot bushings by parent reference.](../cad/axle/FrontAxle.step) | Study |
| P223-47 | 914 341 159 00 | [ArmClampR / ArmClampL Front pivot bracket. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P224-02 | 914 343 107 00 | [TorsionL 17.9 mm torsion bar L. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P224-04 | 914 343 108 00 | [TorsionR 17.9 mm torsion bar R. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P224-07 | 914 341 033 00 | [AdjustR / AdjustL Torsion bar adjuster. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-10 | 914 341 081 05 | [StrutL Left late wedge-pin strut with spindle, steering arm and 76 mm caliper ear spacing.](../cad/axle/FrontAxle.step) | Study |
| P226-12 | 914 341 082 05 | [StrutR Right late wedge-pin strut with spindle, steering arm and 76 mm caliper ear spacing.](../cad/axle/FrontAxle.step) | Study |
| P226-17 | 914 341 903 00 | [InsertR / InsertL Boge insert and gland. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-27 | 901 343 301 00 | [BufferR / BufferL Damper compression stop. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-29 | 914 341 086 00 | [ShieldR / ShieldL Telescoping dust shield. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-32 | 911 341 018 00 | [TopMountR / TopMountL Three-hole strut top mount. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-38 | N 011 021 3 | [TopNutR / TopNutL Strut retaining nut M14. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-49 | 911 341 049 05 | [BallR / BallL Lower ball joint and boot. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P226-62 | 901 341 425 01 | [BallNutR / BallNutL Slotted ball joint retainer. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P227-14 | 911 341 119 07 | [WedgeR / WedgeL Ball joint wedge pin. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P227-18 | 900 089 006 02 | [WedgeWasherR Wedge pin washer R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P227-26 | 900 910 022 09 | [WedgeNutR Wedge pin locknut R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P228-06 | 311 405 625 D | [Front inner tapered bearing, 914-4. Timken L45449 / L45410 reference, 21 rollers. Cage pockets estimated. One bearing shown.](../cad/front-bearings/Inner.step) | Study |
| P228-10 | 311 405 645 | [Front outer tapered bearing, 914-4. Timken LM11749 / LM11710 reference, 14 rollers. Cage pockets estimated. One bearing shown.](../cad/front-bearings/Outer.step) | Study |
| P228-13 | 311 405 641 B | [Front wheel grease seal, 914-4. Competing 38 mm and 40 mm contact references. Inspect both separate CAD alternatives and measure the spindle before selection.](../cad/front-bearings/README.md) | Study |
| P228-15 | 311 405 661 | [ThrustR / ThrustL Keyed thrust washer. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P228-17 | 131 405 669 | [HubNutL Split spindle clamp nut L. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P228-20 | 131 405 670 | [HubNutR Split spindle clamp nut R. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P228-35 | 111 405 691 B | [HubCoverR / HubCoverL Grease cap. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-03 | 914 347 010 06 | [Rack Steering gear with pinion boss and lower flange. Rack travel and internal teeth omitted.](../cad/axle/FrontAxle.step) | Study |
| P230-18 | 914 347 057 00 | [TieBushR / TieBushL Tie rod pivot bush. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-19 | 901 347 191 02 | [BellowsR / BellowsL Rack gaiter. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-20 | 901 347 308 00 | [BandWideR / BandWideL Gaiter retaining band. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-21 | 901 347 309 00 | [BandNarrowR / BandNarrowL Gaiter retaining band. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-23 | 911 347 031 01 | [TieRodR / TieRodL Tie rod and adjusting flats. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-37 | 911 347 322 04 | [RodEndR / RodEndL Outer tie rod ball joint. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-38 | N 011 210 1 | [RodNutR / RodNutL Castellated tie rod nut. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-43 | 901 347 315 03 | [ForkR / ForkL Inner tie rod clevis. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-44 | 911 347 327 00 | [ForkBoltR / ForkBoltL Clevis pivot bolt. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-49 | 914 347 210 00 | [LowerShaft Lower steering shaft and flange. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-50 | 901 347 201 02 | [Coupling Flexible steering disc. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P230-57 | 911 347 029 01 | [ColumnBearing Lower shaft bearing. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P231-03 | 914 347 393 00 | [ColumnBoot Steering shaft bellows. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P231-07 | 914 347 214 02 | [Intermediate Intermediate steering shaft. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P231-18 | 930 347 025 02 | [CardanLowerIn / CardanLowerSpider / CardanLowerOut / CardanUpperIn / CardanUpperSpider / CardanUpperOut Two three-piece universal joints, shared assembly number. Yokes and spiders only. Verify supersession.](../cad/axle/FrontAxle.step) | Study |
| P238-04 | 914 347 061 18 | [MainShaft Steering wheel shaft. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P238-05 | 111 953 535 D | [Guide Guide sleeve. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P238-09 | 914 347 804 11 | [Handwheel Four-spoke 380 mm wheel study. Grip, hub and dish need measurements.](../cad/axle/FrontAxle.step) | Study |
| P238-18 | 900 078 007 02 | [WheelNut Steering wheel nut M18. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P238-23 |  | [HornPad Unmarked butterfly horn pad. Porsche option has no dedicated number on this row.](../cad/axle/FrontAxle.step) | Study |
| P238-25 | 900 042 008 00 | [ColumnClip1 / ColumnClip2 Bearing circlip 1. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P238-27 | 900 052 031 00 | [ColumnRace Column ball bearing envelope. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P238-34 | 914 347 013 03 | [ColumnTube 1974 upper tube with two mounting tabs and four holes. Approximate hole pattern.](../cad/axle/FrontAxle.step) | Study |
| P242-02 | 914 331 057 03 | [WESeatL TATubeL TAShaftL TAEndInL TABushInL TAEndOutL TABushOutL TAInnerL TAOuterL TAThroatL TAPassageL TAEyeL TABraceL TAStay1L TAStay2L TAStay3L Trailing arm with bearing seat, hollow pressings, sleeves, stays, pivot shaft and bushes. Line tabs inferred. Static console conflicts remain. See cad/ga/README.md.](../cad/ga/TrailingArms.FCStd) | Study |
| P242-05 | 914 331 058 03 | [WESeatR TATubeR TAShaftR TAEndInR TABushInR TAEndOutR TABushOutR TAInnerR TAOuterR TAThroatR TAPassageR TAEyeR TABraceR TAStay1R TAStay2R TAStay3R Trailing arm with bearing seat, hollow pressings, sleeves, stays, pivot shaft and bushes. Line tabs inferred. Static console conflicts remain. See cad/ga/README.md.](../cad/ga/TrailingArms.FCStd) | Study |
| P242-08 | 900 074 192 01 | [CamBoltR1 CamBoltR2 CamBoltR3 CamBoltL1 CamBoltL2 CamBoltL3 Six M10 x 55 bolts. The partial thread and hex head follow a DIN 931 comparator. Bench layout only.](../cad/ga/ShimKit.step) | Study |
| P242-10 | N 015 375 1 | [CamLockR1 CamLockR2 CamLockR3 CamLockL1 CamLockL2 CamLockL3 Six M10 lock washers. Free split form follows the replacement kit. Bench layout only.](../cad/ga/ShimKit.step) | Study |
| P242-12 | PCG 331 520 00 | [CamPlugR1 CamPlugR2 CamPlugR3 CamPlugL1 CamPlugL2 CamPlugL3 Six stopper plugs. Underside and retention lip inferred. Bench layout only.](../cad/ga/ShimKit.step) | Study |
| P242-13 | 914 331 051 01 | [TALinkL Outer pivot carrier with three slots. Shim-based pattern hypothesis. Does not register with the trial chassis.](../cad/ga/Arms.step) | Study |
| P242-14 | 914 331 052 01 | [TALinkR Outer pivot carrier with three slots. Shim-based pattern hypothesis. Does not register with the trial chassis.](../cad/ga/Arms.step) | Study |
| P242-15 | 914 331 515 01 | [TAPlateL Stepped pressure plate with three holes. Shim-based pattern hypothesis. Does not register with the trial chassis.](../cad/ga/Arms.step) | Study |
| P242-16 | 914 331 516 01 | [TAPlateR Stepped pressure plate with three holes. Shim-based pattern hypothesis. Does not register with the trial chassis.](../cad/ga/Arms.step) | Study |
| P242-17 | 999 084 029 02 | [PivotNut1R PivotRing1R PivotNut2R PivotRing2R PivotNut1L PivotRing1L PivotNut2L PivotRing2L Four M14 x 1.5 pivot nuts with insert studies. Lock construction and stud engagement unverified.](../cad/ga/RearHardware.step) | Study |
| P242-19 | N 011 534 4 | [PivotFlatR PivotFlatL A15 pivot washers. Outside diameter, thickness and position need checking.](../cad/ga/RearHardware.step) | Study |
| P242-21 | 914 331 533 03 | [CamShim2 2 mm rear alignment shim. Alternative stock thickness. Photo-derived profile and console fit need measurement. Bench layout only.](../cad/ga/ShimKit.step) | Study |
| P242-23 | 914 331 533 04 | [CamShim3 3 mm rear alignment shim. Alternative stock thickness. Photo-derived profile and console fit need measurement. Bench layout. JigShimR JigShimL in cad/ga/Mounts.step for static comparison only. Factory gauge pending.](../cad/ga/ShimKit.step) | Study |
| P242-25 | 914 331 533 05 | [CamShim4 4 mm rear alignment shim. Alternative stock thickness. Photo-derived profile and console fit need measurement. Bench layout only.](../cad/ga/ShimKit.step) | Study |
| P242-29 | 999 053 034 00 | [RBOuterL / RBOuterR / RBInner1L / RBInner1R / RBSeal1L / RBSeal1R / RBBall1N1L / RBBall1N1R / RBBall1N2L / RBBall1N2R / RBBall1N3L / RBBall1N3R / RBBall1N4L / RBBall1N4R / RBBall1N5L / RBBall1N5R / RBBall1N6L / RBBall1N6R / RBBall1N7L / RBBall1N7R / RBBall1N8L / RBBall1N8R / RBBall1N9L / RBBall1N9R / RBBall1N10L / RBBall1N10R / RBBall1N11L / RBBall1N11R / RBBall1N12L / RBBall1N12R / RBBall1N13L / RBBall1N13R / RBBall1N14L / RBBall1N14R / RBInner2L / RBInner2R / RBSeal2L / RBSeal2R / RBBall2N1L / RBBall2N1R / RBBall2N2L / RBBall2N2R / RBBall2N3L / RBBall2N3R / RBBall2N4L / RBBall2N4R / RBBall2N5L / RBBall2N5R / RBBall2N6L / RBBall2N6R / RBBall2N7L / RBBall2N7R / RBBall2N8L / RBBall2N8R / RBBall2N9L / RBBall2N9R / RBBall2N10L / RBBall2N10R / RBBall2N11L / RBBall2N11R / RBBall2N12L / RBBall2N12R / RBBall2N13L / RBBall2N13R / RBBall2N14L / RBBall2N14R. Double row wheel bearing outer ring L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-31 | 914 331 213 00 | [WEPlateL WEPlateR Drawn rear bearing retainers. Image-scaled aperture and four-hole pattern. Static image reference only.](../cad/ga/WheelEnds.step) | Study |
| P242-34 | 900 075 078 03 | [WEFix1L WEFix1R WEFix2L WEFix2R WEFix3L WEFix3R WEFix4L WEFix4R M8 x 15 retainer screws with 1.25 pitch. Suffix selection provisional. Static image reference only.](../cad/ga/WheelEnds.step) | Study |
| P242-38 | 900 027 015 03 | [WERing1L WERing1R WERing2L WERing2R WERing3L WERing3R WERing4L WERing4R B8 split lock rings in nominal compressed position. Section and suffix provisional. Static image reference only.](../cad/ga/WheelEnds.step) | Study |
| P242-45 | 914 331 605 07 | [RearHubL / RearHubR. Four lug wheel hub with turned register L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-48 | 901 332 806 01 | [StubNutL / StubNutR. Slotted rear wheel nut L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-49 | 999 025 046 01 | [StubWasherL / StubWasherR. Hardened stub axle washer L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-50 | N 012 538 1 | [StubPinL / StubPinR. 4 x 40 split pin, straight legs L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-52 | 914 332 009 03 | [HalfShaftL / HalfShaftR / CVCapInL / CVCapInR / CVCapOutL / CVCapOutR / CVBootInL / CVBootInR / CVBootOutL / CVBootOutR / CVBandInL / CVBandInR / CVBandOutL / CVBandOutR. Drive bar with two 33 spline ends L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-57 | 113 517 279 | [CVClipInL / CVClipInR / CVClipOutL / CVClipOutR. Inner shaft retaining clip L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-60 | 113 501 327 | [CVSpringInL / CVSpringInR / CVSpringOutL / CVSpringOutR. Inner conical spring washer L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P242-63 | 914 332 029 03 | [CVRaceInL / CVRaceInR / CVRaceOutL / CVRaceOutR / CVStarInL / CVStarInR / CVStarOutL / CVStarOutR / CVCageInL / CVCageInR / CVCageOutL / CVCageOutR / CVBall1InL / CVBall1InR / CVBall1OutL / CVBall1OutR / CVBall2InL / CVBall2InR / CVBall2OutL / CVBall2OutR / CVBall3InL / CVBall3InR / CVBall3OutL / CVBall3OutR / CVBall4InL / CVBall4InR / CVBall4OutL / CVBall4OutR / CVBall5InL / CVBall5InR / CVBall5OutL / CVBall5OutR / CVBall6InL / CVBall6InR / CVBall6OutL / CVBall6OutR. Inner CV outer race with six tracks L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P243-03 | 914 332 035 00 | [CVLinerInL / CVLinerInR / CVLinerOutL / CVLinerOutR. Inner boot joint seal L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P243-10 | 999 095 019 00 | [CVDowel1InL / CVDowel1InR / CVDowel1OutL / CVDowel1OutR / CVDowel2InL / CVDowel2InR / CVDowel2OutL / CVDowel2OutR. Inner split locating pin 1 L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P243-12 | 914 332 237 01 | [CVSealInL / CVSealInR / CVSealOutL / CVSealOutR. Inner flange paper gasket L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P243-14 | 914 332 223 01 | [RearStubL / RearStubR. Rear stub axle with 37 spline shank L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P243-18 | N 911 082 01 | [CVScrew1InL / CVScrew1InR / CVScrew1OutL / CVScrew1OutR / CVScrew2InL / CVScrew2InR / CVScrew2OutL / CVScrew2OutR / CVScrew3InL / CVScrew3InR / CVScrew3OutL / CVScrew3OutR / CVScrew4InL / CVScrew4InR / CVScrew4OutL / CVScrew4OutR. Inner M8 x 45 multiple tooth screw 1 L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P243-24 | 901 332 191 00 | [CVBridge1InL / CVBridge1InR / CVBridge1OutL / CVBridge1OutR / CVBridge2InL / CVBridge2InR / CVBridge2OutL / CVBridge2OutR. Inner paired bolt plate 1 L. Static study. Details may share a parent reference. See cad/drive for sources and limits.](../cad/drive/Drivetrain.step) | Study |
| P245-12 | 914 333 051 02 | [BogeTubeR BogeTubeL BogeEyeR BogeEyeL BogeBushR BogeBushL BogeSleeveR BogeSleeveL BogeGuideR BogeGuideL BogeWiperR BogeWiperL BogeRodR BogeRodL. Boge pair, exterior studies only. Lower eye exceeds trial pin stack. No travel inference.](../cad/ga/Boge.step) | Study |
| P245-22 | 914 333 521 01 | [StrutCup Lower spring seat, Boge. PET 502-00. Lower plate for the Boge study. Confirm section and drain holes.](../cad/ga/Strut.step) | Study |
| P245-31 | 914 333 503 00 | [BogeCapR BogeCapL. Stepped caps under the buffer washers. Profile estimated from 502-00.](../cad/ga/Boge.step) | Study |
| P245-33 | 901 333 511 00 | [StrutStopDisc Bump stop backing washer. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-34 | 914 333 053 01 | [StrutStop Rear damper compression buffer. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-38 | 914 333 901 00 | [StrutCoil Rear coil spring, one of pair, free length. PET 502-00. One spring from the pair. Free length 471 mm, 95 mm mean diameter, 9.6 mm wire, 11.5 turns with 10 active. End pitch and grinding estimated.](../cad/ga/Strut.step) | Study |
| P245-41 | 914 333 522 01 | [StrutHat Dished upper spring seat. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-43 | 914 333 515 01 | [StrutSeatDisc Upper seat load washer. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-44 | 914 333 516 00 | [StrutSleeve Flanged threaded sleeve M12 x 1.5. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-45 | 914 333 513 01 | [StrutLower Lower articulated ring. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-46 | 914 333 514 01 | [StrutUpper Upper articulated ring. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-48 | 914 333 515 00 | [StrutTopDisc Dished top washer. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-50 |  | [StrutNut Upper locking nut M12 x 1.5, thread envelope. PET 502-00. M12 x 1.5 envelope from Group 5. No confirmed four-cylinder service number.](../cad/ga/Strut.step) | Study |
| P245-53 | 914 559 281 10 | [StrutCap Domed rear strut dust cap. PET 502-00. Right rear tower interface study. Measure the original before using this geometry.](../cad/ga/Strut.step) | Study |
| P245-54 | 914 333 565 01 | [ShockPinR ShockPinL Lower shock pin with ball, photo-based service version. Also listed at P246-03. Plain head unresolved.](../cad/ga/RearHardware.step) | Study |
| P245-55 | 914 333 566 00 | [ShockFlatR ShockFlatL Lower shock washer. PET silhouette, dimensions estimated.](../cad/ga/RearHardware.step) | Study |
| P245-56 | 900 027 018 01 | [ShockLockR ShockLockL B18 lock ring, free state. DIN 127 B comparison.](../cad/ga/RearHardware.step) | Study |
| P245-58 | 900 078 007 02 | [ShockNutR ShockNutL M18 x 1.5 shock nut with modeled thread. DIN 934 comparison.](../cad/ga/RearHardware.step) | Study |
| P245-60 | 914 333 055 06 | [SwayBar Optional 16 mm stabilizer with integral ball ends. Photo-based plan and trial bend radii.](../cad/ga/RearSway.step) | Study |
| P245-62 | 914 333 057 00 | [SwayLinkR SwayLinkL Drop links with flared weld lands and eye rings. Verify spacing. GRV is an alternate finish.](../cad/ga/RearSway.step) | Study |
| P246-02 | 901 343 782 00 | [SwayTopR SwayFootR SwayTopL SwayFootL Four articulated bushings. Captive lips with an estimated spherical pocket.](../cad/ga/RearSway.step) | Study |
| P246-03 | 914 333 565 01 | [ShockPinR ShockPinL Same two pins as P245-54 at stabilizer callout 23. Shared reference only, no additional quantity. SwayPinR SwayPinL reuse these parts in cad/ga/SwayComparison.FCStd.](../cad/ga/RearHardware.step) | Study |
| P246-04 | 901 333 793 01 | [SwayBlockR SwayBlockL Split rubber supports for the 16 mm bar. Section inferred from photos.](../cad/ga/RearSway.step) | Study |
| P246-06 | 901 333 753 01 | [SwayBowR SwayBowL Pressed two-hole straps. Check pitch and arch profile.](../cad/ga/RearSway.step) | Study |
| P246-09 | 900 075 087 03 | [SwayBolt1R SwayBolt2R SwayBolt1L SwayBolt2L M8 x 16 support bolts. Only one catalog suffix represented.](../cad/ga/RearSway.step) | Study |
| P246-13 | 900 027 015 03 | [SwayLock1R SwayLock2R SwayLock1L SwayLock2L B8 split rings in a compressed comparison state.](../cad/ga/RearSway.step) | Study |
| P246-15 | 914 501 259 10 | [SwayBaseR SwayBaseL Stepped mounts through 1974. Captive nut and flange geometry based on a repair kit.](../cad/ga/RearSway.step) | Study |
| P246-17 | 914 501 532 71 | [SwayPatchR SwayPatchL Early reinforcement plates with five openings. Verify hand and floor interface.](../cad/ga/RearSway.step) | Study |
| P251-02 | 999 985 056 X0 | [165 R15 representative tire. Four road positions. Tread and bead geometry estimated. PET replacement reference only. See cad/ga/wheel-audit.json for rear tire interference checks at zero and nominal camber. See cad/ga/SpareFit.step for StowTire. Fifth tire in the front luggage compartment. Verify inclination and supports.](../cad/fitments/Road.step) | Study |
| P251-12 | 183 601 139 A | [Four bolts per steel wheel. Simplified shank and head. Verify thread and seat.](../cad/fitments/Road.step) | Study |
| P251-29 | 914 361 016 00 | [1974 sport steel wheel. 5.5J x 15 H2 ET40, 4 x 130. Four road positions. See cad/ga/wheel-audit.json for rear tire interference checks at zero and nominal camber. See cad/ga/SpareFit.step for StowRim. Fifth ET40 sport wheel, face down.](../cad/fitments/Road.step) | Study |
| P251-31 | 914 361 305 00 | [Wheel center cap. Retention inferred.](../cad/fitments/Road.step) | Study |
| P254-18 | 411 407 075 B | [Late 914-4 front rotor with integral bearing hub. 281 x 11 mm, 92.2 mm overall height. Bearing seats and register require measurement.](../cad/discs/FrontDisc.step) | Study |
| P254-24 | 914 351 801 02 | [SplashR Formed front brake splash plate R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P254-34 | N 010 235 3 | [ShieldBolt1R M8 splash plate screw 1 R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P254-40 | 900 027 015 02 | [ShieldLock1R B8 split washer 1 R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P254-54 | 914 351 425 00 | [CaliperInL Inboard caliper casting L. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P254-58 | 914 351 426 00 | [CaliperInR Inboard caliper casting R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-03 | 411 615 141 A | [BridgeBolt1R Caliper through bolt 1 R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-11 | 411 615 143 A | [BridgeBolt3R Caliper through bolt 3 R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-22 | 914 351 918 00 | [PistonInR Inboard 42 mm cup piston R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-29 | 411 615 261 A | [PadPin1R Pad retaining pin 1 R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-35 |  | [BleederBottomR Bottom bleeder screw R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-38 |  | [BleedCapBottomR Bottom bleeder dust cap R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-51 | 411 615 269 A | [PadSpringR Pad expansion spring R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-56 | 411 615 291 | [BoltLockR Paired caliper tab washer R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P255-59 | N 010 127 4 | [CaliperBoltBottomR Bottom M12 caliper bolt R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P256-16 | 914 351 905 01 | [BackingInR Inboard brake pad backing plate R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P256-26 | 411 698 471 A | [BoreSealInR Inboard piston seal R. Photo reconstruction. Dimensions and fit unverified.](../cad/axle/FrontAxle.step) | Study |
| P258-06 | 914 352 401 10 | [Rear solid rotor, 282 x 9.5 mm. The master shows the Sebro 72.5 mm height. A separate 79.5 mm catalog alternative needs verification.](../cad/discs/README.md) | Study |
| P258-07 | 900 013 037 02 | [Rear rotor countersunk screw, M6 x 12. Four occurrences. Head and drive estimated, simplified thread envelope.](../cad/discs/Retainer.step) | Study |
| P274-02 | 914 424 019 02 | [ShiftHousing. Drawn shift tower with rolled collar. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-15 | 901 424 132 00 | [LeverGuide. Shift lever guide bushing. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-16 | 914 424 016 02 | [GearLever. Side-shift lever with cross-bored foot. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-17 | 914 424 169 01 | [ShiftPivot. Shift foot spacer sleeve. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-18 | 914 424 171 01 | [SelectorFork. Offset selector clevis. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-35 | 914 424 901 00 | [ShiftGaiter. Hollow molded gear lever bellows. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-38 | 901 424 014 00 | [ShiftKnob. Five-speed knob with recessed dog-leg gate. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-40 | 900 075 078 02 | [ShiftScrew1 / ShiftScrew2 / ShiftScrew3. M8 x 15 gearshift flange screw 1. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-44 | 900 027 015 02 | [ShiftRing1 / ShiftRing2 / ShiftRing3. B8 lock washer 1. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P274-52 | 914 424 065 00 | [SelectorRod. Forward selector tube in tunnel. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. Alternate in cad/ga/EngineServices.step. LinkTube. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/controls/Controls.step) | Study |
| P274-53 | 911 424 221 00 | [LinkKnuckle. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P274-54 | 911 424 223 03 | [LinkBushL, LinkBushR. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P274-56 | 900 092 002 01 | [LinkPin. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P274-58 | 914 424 063 00 | [LinkRod. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P274-59 | 914 424 241 02 | [LinkHead. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P274-60 | 901 424 229 00 | [LinkScrewFront, LinkScrewRear. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P274-61 | 911 424 139 00 | [LinkCup. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car. cad/ga/RearConnections.step includes TrialSocket. Image reference CAD. Flared opening for the 15-pose shift study. Retention and travel unverified.](../cad/ga/EngineServices.step) | Study |
| P274-63 | 914 424 224 03 | [LinkRing. Image reference CAD. Static side shift trial. Check bends, guide and joint centres on a late car.](../cad/ga/EngineServices.step) | Study |
| P277-07 | 914 424 053 01 | [ParkPin. Pivot on inner longitudinal. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P277-10 | 914 424 056 02 | [ParkLever. Late parking brake lever. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P277-13 | 914 424 255 02 | [ParkRod. Release pushrod, straight section. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P277-24 | 914 424 247 00 | [ParkBushOut / ParkBushIn. Parking brake pivot bush Out. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P277-28 | 901 424 523 01 | [ParkButton. Thumb release button. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P277-29 | 901 424 521 01 | [ParkGrip. Molded handbrake grip. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P277-31 | 914 424 541 00 | [ParkSector. Parking brake locking segment. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P278-49 | 914 424 073 02 | [HeatBase, HeatLever. Image reference CAD. Provisional lever and wire geometry. Verify stroke and installed length.](../cad/ga/EngineServices.step) | Study |
| P278-56 | 914 424 792 01 | [HeatGrip. Image reference CAD. Provisional lever and wire geometry. Verify stroke and installed length.](../cad/ga/EngineServices.step) | Study |
| P279-21 | PCG 424 075 01 | [HeatWireL, HeatWireR. Image reference CAD. Provisional lever and wire geometry. Verify stroke and installed length.](../cad/ga/EngineServices.step) | Study |
| P279-29 | 113 711 691 | [HeatSealL, HeatSealR. Image reference CAD. Provisional lever and wire geometry. Verify stroke and installed length.](../cad/ga/EngineServices.step) | Study |
| P279-30 | 311 129 777 | [HeatPinL, HeatPinR. Image reference CAD. Provisional lever and wire geometry. Verify stroke and installed length.](../cad/ga/EngineServices.step) | Study |
| P281-05 | 901 423 010 01 | [GasPedal / GasFoot / GasPin. Accelerator with longitudinal tread and hinge eye. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P281-32 | 914 423 227 01 | [ThrottleLink. Accelerator push rod. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P281-39 | 914 423 067 00 | [AuxGAStand, AuxGAWire, AuxGAStop. GA throttle end only. The trial support has no confirmed part number and is indexed here for context. Pedal run, sheath and adjustment travel outstanding.](../cad/ga/AirControls.step) | Study |
| P282-24 | 911 423 065 02 | [PedalCradle. Bent bearing bracket with two bored webs. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P282-53 | 911 423 341 01 | [CradleBush1 / CradleBush2. Outer cross-shaft bushing 1. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P282-54 | 901 423 320 01 | [PedalShaft. Clutch cross shaft. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P282-56 | 901 423 312 00 | [ClutchArm. Clutch pedal arm and pivot boss. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P282-61 | 914 423 034 00 | [ClutchHead. Upper clutch pedal and adjustable shoe. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P283-02 | 914 423 210 00 | [ClutchPad / BrakePad. Chevron tread sleeve for clutch. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P283-03 | 901 423 053 02 | [BrakeArm. Brake pedal arm and pivot boss. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P283-04 | 911 423 542 00 | [BrakeSleeve. Brake pedal bushing. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P291-03 | 914 501 937 11 | [C01 Front cabin pan · PP344  /  C02 Rear cabin pan · PP345 TubC01 / TubC02 in cad/ga/Tub.step. Alternative cabin geometry for the registered GA, pending a shell survey.](../cad/center.step) | Study |
| P291-04 | 914 501 938 11 | [F01 Rack shelf with local aperture on the lower steering shaft axis. Verify its size and location. See cad/ga/FrontBay.step for BayPan revised front return and spare recess. Verify spare position and towing bracket. See cad/ga/SpareFit.step for StowPan. Relocated draw for fifth wheel and saddle.](../cad/axle/FrontAxle.step) | Study |
| P291-06 | 914 501 059 00 | [F10L Cross-tube seat insert L · 801-05/3, interface proxy  /  F10R Cross-tube seat insert R · 801-05/3, interface proxy](../cad/front.step) | Study |
| P291-10 | 914 501 057 00 | [F08L A-arm front reinforcement L · RD PP337A, simplified bosses  /  F08R A-arm front reinforcement R · RD PP337A, simplified bosses](../cad/front.step) | Study |
| P291-13 | 914 501 531 10 | [StowEye. Two-bore towing eye under the revised pan. No load validation.](../cad/ga/SpareFit.step) | Study |
| P291-14 | 914 501 062 13 | [ClutchTube / ThrottleTube / TubeSupport1 / TubeSupport2 / TubeSupport3 / C03 / ShiftDoubler. Clutch cable conduit in tunnel. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. TubC03 / TubClutchTube / TubThrottleTube in cad/ga/Tub.step. Alternative cabin geometry for the registered GA, pending a shell survey. TubeSupport3 repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json. Alternate in cad/ga/EngineServices.step. HeatTunnel. Image reference CAD. Trial openings for rear services. Do not drill from this layout.](../cad/controls/Controls.step) | Study |
| P291-16 | 914 501 109 10 | [C04 Seat crossmember · PP355 TubC04 in cad/ga/Tub.step. Alternative cabin geometry for the registered GA, pending a shell survey.](../cad/center.step) | Study |
| P291-40 | 914 501 164 10 | [F09L Cross-tube mounting saddle L · PP335C form, right ID unresolved](../cad/front.step) | Study |
| P291-43 |  | [F09R Cross-tube mounting saddle R · PP335C form, right ID unresolved](../cad/front.step) | Study |
| P291-61 | 914 504 912 10 | [C12 Rear tunnel access lid · PET 801-05 rear C12 repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/center.step) | Study |
| P292-01 | 914 504 025 10 | [C11 Front tunnel access lid · PET 801-05 front](../cad/center.step) | Study |
| P292-07 | 914 501 408 10 | [StowSaddle. Saddle on the pan underside. Verify welds, shape and station.](../cad/ga/SpareFit.step) | Study |
| P292-20 | 914 502 109 10 | [BayBraceL US front cross panel reinforcement. Curved lip and three pierced ribs from 1974 photos. Verify section and weld lands.](../cad/ga/FrontBay.step) | Study |
| P292-24 | 914 502 110 10 | [BayBraceR US front cross panel reinforcement. Curved lip and three pierced ribs from 1974 photos. Verify section and weld lands.](../cad/ga/FrontBay.step) | Study |
| P294-03 | 914 501 435 10 | [C06L Inner longitudinal L · PP352L / cabin section  /  R06L Rising box section L · 801-10/1 rear continuation / PP351  /  R10L Engine sealing shelf L · RD PP319L shape, PET side precedence RegRailL. Alternative fit study in cad/ga/Datums.step. Body registration unverified. TubC06L / TubR06L in cad/ga/Tub.step. Alternative cabin geometry for the registered GA, pending a shell survey. See cad/ga/wheel-audit.json for rear tire interference checks at zero and nominal camber. FitR06L in cad/ga/Returns.step belongs to the provisional BodyFit study. JigR06L in cad/ga/Mounts.step for static comparison only. Factory gauge pending.](../cad/chassis.step) | Study |
| P294-11 | 914 501 436 12 | [C06R Inner longitudinal R · PP352R / cabin section  /  R06R Rising box section R · 801-10/1 rear continuation / PP351  /  R10R Engine sealing shelf R · RD PP319R shape, PET side precedence RegRailR. Alternative fit study in cad/ga/Datums.step. Body registration unverified. TubC06R / TubR06R in cad/ga/Tub.step. Alternative cabin geometry for the registered GA, pending a shell survey. See cad/ga/wheel-audit.json for rear tire interference checks at zero and nominal camber. FitR06R in cad/ga/Returns.step belongs to the provisional BodyFit study. JigR06R in cad/ga/Mounts.step for static comparison only. Factory gauge pending. Alternate in cad/ga/EngineServices.step. PumpShelf. Image reference CAD. Trial openings for rear services. Do not drill from this layout. cad/ga/RearConnections.step includes RouteShelf. Image reference CAD. PET routing study. Verify shelf holes, hose paths, connections and engine endpoints.](../cad/chassis.step) | Study |
| P294-19 | 914 501 044 11 | [R07R Inner trailing-arm console R · PP318 form, mirror provisional  /  R08R Outer console mounting pad R · Body-side three-hole support, PET 501-00/2 interface FitR07R FitR08R in cad/ga/Returns.step belongs to the provisional BodyFit study. JigR08R JigR07R in cad/ga/Mounts.step for static comparison only. Factory gauge pending.](../cad/rear.step) | Study |
| P294-23 | 914 501 017 10 | [R07L Inner trailing-arm console L · PP318 form, mirror provisional  /  R08L Outer console mounting pad L · Body-side three-hole support, PET 501-00/2 interface FitR07L FitR08L in cad/ga/Returns.step belongs to the provisional BodyFit study. JigR08L JigR07L in cad/ga/Mounts.step for static comparison only. Factory gauge pending.](../cad/rear.step) | Study |
| P294-27 | 914 501 183 10 | [MountSeatL. Carrier pocket study in cad/ga/Carrier.step uses 8.7 mm bores. Installed R09 has 7 mm bores. RegSeatL. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/rear.step) | Study |
| P294-30 | 914 501 184 10 | [MountSeatR. Carrier pocket study in cad/ga/Carrier.step uses 8.7 mm bores. Installed R09 has 7 mm bores. RegSeatR. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/rear.step) | Study |
| P294-42 | 914 501 825 10 | [R11L Engine seal channel L · PP350  /  R11R Engine seal channel R · PP350](../cad/rear.step) | Study |
| P294-49 | 914 507 015 10 | [R02 Rear luggage floor to side walls. R03 partition remains in cad/review/chassis/Vehicle/Vehicle.step. Image reference study. Fit unverified. HangSaddleL / HangSaddleR / HangChannel. See cad/ga/Transmission.step for the trial floor reinforcement, tracked under the floor assembly.](../cad/seams/Seams.step) | Study |
| P294-61 | 914 501 077 10 | [R12L Upper shock tower L · 801-10/15 tower and reinforcement study FitR12L in cad/ga/Returns.step belongs to the provisional BodyFit study.](../cad/rear.step) | Study |
| P295-01 | 914 501 078 10 | [R12R Upper shock tower R · 801-10/15 tower and reinforcement study FitR12R in cad/ga/Returns.step belongs to the provisional BodyFit study.](../cad/rear.step) | Study |
| P295-12 | 914 501 594 11 | [R05 Underslung heat shield · 801-10/17](../cad/rear.step) | Study |
| P297-05 | 914 501 033 10 | [F05L Wheelhouse to front floor and hinge pillar. Shared F06L strut seat remains in cad/review/chassis/Vehicle/Vehicle.step. Image reference study. Fit unverified. TroughSideL in cad/ga/Gutter.step studies the upper return in the revised body frame. AssistSeatL in cad/ga/Release.step studies the notched hood spring anchor.](../cad/seams/Seams.step) | Study |
| P297-06 | 914 501 034 10 | [F05R Wheelhouse to front floor and hinge pillar. Shared F06R strut seat remains in cad/review/chassis/Vehicle/Vehicle.step. Image reference study. Fit unverified. TroughSideR in cad/ga/Gutter.step studies the upper return in the revised body frame. AssistSeatR in cad/ga/Release.step studies the notched hood spring anchor.](../cad/seams/Seams.step) | Study |
| P297-07 | 914 502 031 12 | [F03 Front closing panel. TroughNose in cad/ga/Gutter.step studies the upper return in the revised body frame. NosePanel and NoseSeat in cad/ga/NosePanel.step study the 1972–74 pressing and three-point lock support. Legacy floor and pocket interfaces remain unresolved. See cad/ga/LampMount.step for LiftNose. Alternate upper ends for lamp travel.](../cad/front.step) | Study |
| P297-16 | 914 501 051 10 | [F04 Fuel tank divider end lands and folded returns. Image reference study. Fit unverified. See cad/ga/SpareFit.step for StowDivider. Trial lower relief under the original top return. Verify fuel tank clearance.](../cad/seams/Seams.step) | Study |
| P297-24 | 914 502 041 11 | [F07L Headlamp pocket with front return and outer cheek. Image reference study. Fit unverified. TroughBucketL TroughStepL in cad/ga/Gutter.step studies the upper return in the revised body frame. See cad/ga/FrontBay.step for BayPocketL BayRailL left pocket and weatherstrip seat. See cad/ga/LampMount.step for LiftWellL. Extended outer pivot land and inboard holes.](../cad/seams/Seams.step) | Study |
| P297-27 | 914 502 042 11 | [F07R Headlamp pocket with front return and outer cheek. Image reference study. Fit unverified. TroughBucketR TroughStepR in cad/ga/Gutter.step studies the upper return in the revised body frame. See cad/ga/FrontBay.step for BayPocketR BayRailR right pocket and weatherstrip seat. See cad/ga/LampMount.step for LiftWellR. Extended outer pivot land and inboard holes.](../cad/seams/Seams.step) | Study |
| P297-30 | 914 502 429 10 | [BucketDrainInnerR BucketDrainInnerL. Headlamp drain in the original F07 frame. Verify suffix, tube section and length. See cad/ga/FrontBay.step for BayDrainInnerL BayDrainInnerR relocated for the revised wells.](../cad/ga/HoodDetail.step) | Study |
| P297-33 | 914 502 429 11 | [BucketDrainOuterR BucketDrainOuterL. Headlamp drain in the original F07 frame. Verify suffix, tube section and length. See cad/ga/FrontBay.step for BayDrainOuterL BayDrainOuterR relocated for the revised wells.](../cad/ga/HoodDetail.step) | Study |
| P297-36 | 914 501 903 10 | [U05L Hinge pillar with lower flanges at the longitudinal. Image reference study. Fit unverified. FitU05L in cad/ga/Skins.step belongs to the provisional BodyFit study.](../cad/seams/Seams.step) | Study |
| P297-37 | 914 501 904 10 | [U05R Hinge pillar with lower flanges at the longitudinal. Image reference study. Fit unverified. FitU05R in cad/ga/Skins.step belongs to the provisional BodyFit study.](../cad/seams/Seams.step) | Study |
| P297-38 | 914 502 425 10 | [U06L Cowl corner tie L · 801-15/8, approximate corner return  /  U06R Cowl corner tie R · 801-15/8, approximate corner return](../cad/upper.step) | Study |
| P297-45 | 914 502 011 11 | [R01 Upper cabin back panel · 801-15/10  /  U09 Rear window inner panel · 801-15/10, upper continuation  /  U10 Rear window seat and return · 801-15/10, folded aperture edge RegUpper. Alternative fit study in cad/ga/Datums.step. Body registration unverified.](../cad/chassis.step) | Study |
| P297-53 | 914 501 119 14 | [MountWall. C05 lower firewall. See cad/ga/Carrier.step for the repair-panel pressing trial. RegWall. Alternative fit study in cad/ga/Datums.step. Body registration unverified. TubC05 in cad/ga/Tub.step. Alternative cabin geometry for the registered GA, pending a shell survey. PortRear in cad/ga/FrontCircuits.step adds trial fuel ports. Verify on a shell. Alternate in cad/ga/EngineServices.step. HeatWall. Image reference CAD. Trial openings for rear services. Do not drill from this layout.](../cad/center.step) | Study |
| P297-60 | 914 501 941 11 | [R13L Luggage side wall and gutter L · 801-15/13, aft return  /  R14L Engine bay side closing panel L · PP331 region / 801-15/13  /  U14L Rear wheelhouse crown and arch lip L · 801-15/13, estimated wheel envelope  /  U15L Rear inner arch cheek and tie flanges L · 801-15/13, forward ports and aft return  /  U16L Sail base closing return L · 801-15/13, estimated wheelhouse to sail joint FitR13L FitR14L in cad/ga/Returns.step belongs to the provisional BodyFit study. FitU14L FitU15L in cad/ga/Arches.step belongs to the provisional BodyFit study.](../cad/chassis.step) | Study |
| P298-08 | 914 501 944 11 | [R13R Luggage side wall and gutter R · 801-15/13, aft return  /  R14R Engine bay side closing panel R · PP331 region / 801-15/13  /  U14R Rear wheelhouse crown and arch lip R · 801-15/13, estimated wheel envelope  /  U15R Rear inner arch cheek and tie flanges R · 801-15/13, forward ports and aft return  /  U16R Sail base closing return R · 801-15/13, estimated wheelhouse to sail joint FitR13R FitR14R in cad/ga/Returns.step belongs to the provisional BodyFit study. FitU14R FitU15R in cad/ga/Arches.step belongs to the provisional BodyFit study.](../cad/chassis.step) | Study |
| P298-15 | 914 502 035 10 | [U13L Ribbed sail reinforcement L · 801-15/14, fan beads](../cad/upper.step) | Study |
| P298-18 | 914 502 036 10 | [U13R Ribbed sail reinforcement R · 801-15/14, fan beads](../cad/upper.step) | Study |
| P298-21 | 914 502 033 10 | [U08 Targa bar inner closing plate · 801-15/15](../cad/upper.step) | Study |
| P298-25 | 914 502 243 10 | [U17L Upper sail corner tie L · 801-15/16, corner joint study](../cad/upper.step) | Study |
| P298-27 | 914 502 244 10 | [U17R Upper sail corner tie R · 801-15/16, corner joint study](../cad/upper.step) | Study |
| P298-29 | 914 501 030 10 | [R17L Rear lid hinge cup L · PP312 / PET 801-15 item 17, mapping tentative  /  R17R Rear lid hinge cup R · PP312 / PET 801-15 item 17, mapping tentative](../cad/rear.step) | Study |
| P298-36 | 914 501 013 10 | [C07L Sill closure with three provisional lower clearance holes.](../cad/rockers/Rockers.step) | Study |
| P298-38 | 914 501 014 10 | [C07R Sill closure with three provisional lower clearance holes.](../cad/rockers/Rockers.step) | Study |
| P298-40 | 914 501 089 10 | [C10L Left threshold with six upper rivet holes. Pattern estimated.](../cad/rockers/Rockers.step) | Study |
| P298-43 | 914 501 090 10 | [C10R Right threshold with six upper rivet holes. Pattern estimated.](../cad/rockers/Rockers.step) | Study |
| P298-50 | 914 511 231 10 | [ReleaseTube. Same guide as P315-08. One physical tube shared between diagrams.](../cad/ga/Release.step) | Study |
| P298-54 | 914 501 587 10 | [R16 Battery tray · PP316](../cad/rear.step) | Study |
| P298-55 | 914 501 073 10 | [R15 Battery pedestal · PP317](../cad/rear.step) | Study |
| P298-61 | 914 559 252 10 | [NoseCap1 NoseCap2 NoseCap3 NoseCap4 NoseCap5 NoseCap6 NoseCap7 NoseCap8 NoseCap9. Nine recessed front panel plugs. Hole size and rubber fit unmeasured.](../cad/ga/NosePanel.step) | Study |
| P298-62 | 914 501 151 10 | [C09L Jack receiver reinforcement L · PP302  /  C09R Jack receiver reinforcement R · PP302](../cad/center.step) | Study |
| P299-02 | 914 501 153 10 | [C08L Jack receiver tube L · PP303  /  C08R Jack receiver tube R · PP303](../cad/center.step) | Study |
| P301-05 | 914 501 195 10 | [U03 formed windshield frame with hollow posts and header. U02 intake trough and U04 curved glass seat share the firewall row. U18 footwell corners meet the revised wheelhouses in cad/seams/Seams.step. Parent number only.](../cad/windshield/Windshield.step) | Study |
| P301-08 | 914 503 057 10 | [U01 crowned cowl, front hood gutter, wiper dishes and rear return against the windshield frame. Photo study.](../cad/windshield/Windshield.step) | Study |
| P301-09 | 914 503 065 11 | [R04 Rear cross panel and lamp apertures · PP334 / 801-20/3, R09 rear lamp lands](../cad/rear.step) | Study |
| P301-16 | 914 503 903 11 | [E02L Left rear quarter with rolled wheel opening, finger recess and lamp return. Image reference CAD. Verify against original parts. See the master for U11L lock pillar and U12L sail panel under this row. U11L lower pillar return in cad/seams/Seams.step shares this parent row. FitE02L in cad/ga/Skins.step belongs to the provisional BodyFit study. See cad/ga/BodyFit.FCStd for the revised station relative to the wheel centers.](../cad/rear/QuarterL.step) | Study |
| P301-20 | 914 503 904 11 | [E02R Right rear quarter with rolled wheel opening, finger recess and lamp return. Image reference CAD. Verify against original parts. See the master for U11R lock pillar and U12R sail panel under this row. U11R lower pillar return in cad/seams/Seams.step shares this parent row. FitE02R in cad/ga/Skins.step belongs to the provisional BodyFit study. See cad/ga/BodyFit.FCStd for the revised station relative to the wheel centers.](../cad/rear/QuarterR.step) | Study |
| P301-30 | 914 503 603 10 | [U07 Targa bar outer crown · 801-20/5, open roof cap](../cad/upper.step) | Study |
| P302-16 | 914 503 307 10 | [BrowL fixed left eyebrow. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P302-19 | 914 503 308 10 | [BrowR fixed right eyebrow. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P302-23 | 914 503 125 10 | [B11L Left removable rocker cover. Formed steel study with stepped returns and recessed jack seat.](../cad/rockers/Rockers.step) | Study |
| P302-24 | 914 503 126 10 | [B11R Right removable rocker cover. Formed steel study with stepped returns and recessed jack seat.](../cad/rockers/Rockers.step) | Study |
| P302-25 | 914 559 267 10 | [B12L / B12R Jack aperture caps with socket, internal webs and shallow face detail. Check retention.](../cad/rockers/Rockers.step) | Study |
| P302-26 | 999 591 550 40 | [SillRivet and SillDrive. Six split sleeves and six pins per side, 12 complete rivets. Shared number.](../cad/rockers/Rockers.step) | Study |
| P302-27 | 900 187 017 02 | [SillTapping. Two 4.2 x 19 hex screws per side. Thread envelope only.](../cad/rockers/Rockers.step) | Study |
| P302-29 | 914 559 127 10 | [SillSpacer. Two contoured end spacers per side. Verify thickness under load.](../cad/rockers/Rockers.step) | Study |
| P302-30 | 900 025 002 02 | [SillSmallFlat. Four 4.3 mm end washers. One finish variant assumed.](../cad/rockers/Rockers.step) | Study |
| P302-34 | 999 507 229 00 | [SillClip. Four U-shaped speed nuts. No thread engagement or spring check.](../cad/rockers/Rockers.step) | Study |
| P302-35 | N 014 139 5 | [SillLower. Three slotted M6 x 12 screws per side. Thread and captive anchor unverified.](../cad/rockers/Rockers.step) | Study |
| P302-37 | N 011 524 7 | [SillLargeFlat. Six lower 6.4 mm washers. One finish variant assumed.](../cad/rockers/Rockers.step) | Study |
| P302-41 | 900 114 002 02 | [SillTooth. Six internal tooth washers. Flat tooth envelope, preload unknown.](../cad/rockers/Rockers.step) | Study |
| P302-47 | 914 503 044 10 | [B16R Right fixed corner cover with grille return and mounting bosses.](../cad/tail/Hatch.step) | Study |
| P302-50 | 914 503 043 10 | [B16L Left fixed corner cover with grille return and mounting bosses.](../cad/tail/Hatch.step) | Study |
| P304-03 | 914 503 023 10 | [B02 sloped front rubber cap with moulded ridge and mounting sockets. Photo study, placement and dimensions unverified.](../cad/fenders/Bumper.step) | Study |
| P304-15 | 914 503 027 10 | [B06 Rear upper moulding with raised centre relief and two underside pockets.](../cad/tail/Bumper.step) | Study |
| P304-23 | 914 503 121 10 | [B09 inset standard front valance with rolled lower edge. Photo study, placement and dimensions unverified.](../cad/fenders/Bumper.step) | Study |
| P305-05 | 914 505 084 10 | [B01 bowed chrome bumper shell, rolled returns and grille openings. Photo study, placement and dimensions unverified.](../cad/fenders/Bumper.step) | Study |
| P305-36 | 914 505 063 10 | [B03L left US rubber over-rider and studs. Photo study, placement and dimensions unverified.](../cad/fenders/Bumper.step) | Study |
| P305-38 | 914 505 064 10 | [B03R right US rubber over-rider and studs. Photo study, placement and dimensions unverified. See cad/ga/BodyFit.FCStd for the revised station relative to the wheel centers.](../cad/fenders/Bumper.step) | Study |
| P305-49 | 914 503 009 10 | [B10 Curved rear apron with single driver-side exhaust relief. Verify exhaust option.](../cad/tail/Bumper.step) | Study |
| P306-04 | 914 505 092 10 | [B05 Chrome shell with drawn plate recess, wraparound corners and mounting bridges.](../cad/tail/Bumper.step) | Study |
| P306-15 | PCG 722 107 10 | [B08 Lip plug and left-side tow access. Size estimated.](../cad/tail/Bumper.step) | Study |
| P306-27 | 914 505 085 10 | [B07L Left hollow rubber guard with moulded bosses and paired studs.](../cad/tail/Bumper.step) | Study |
| P306-28 | 914 505 086 10 | [B07R Right hollow rubber guard with moulded bosses and paired studs. See cad/ga/BodyFit.FCStd for the revised station relative to the wheel centers.](../cad/tail/Bumper.step) | Study |
| P314-03 | 914 511 001 10 | [E05 Front lid outer skin · 803-00/1, double crown and two headlamp cutouts  /  E06 Front lid inner perimeter · 803-00/1, estimated return depth and hinge holes FitE05 in cad/ga/Skins.step belongs to the provisional BodyFit study. HoodWeb HoodDoubler in cad/ga/HoodDetail.step are the revised inner pressing and upper lock reinforcement. Stamping depths unmeasured.](../cad/exterior.step) | Study |
| P314-04 | 914 511 035 10 | [HingeArmL. Front lid hinge from PET and used hinge photos. Check bolt spacing and pivot on the car. TraceArmL in cad/ga/HingeTrace.step revises the throat from two views. See the cowl comparison before use.](../cad/ga/HoodDetail.step) | Study |
| P314-05 | 914 511 036 10 | [HingeArmR. Front lid hinge from PET and used hinge photos. Check bolt spacing and pivot on the car. TraceArmR in cad/ga/HingeTrace.step revises the throat from two views. See the cowl comparison before use.](../cad/ga/HoodDetail.step) | Study |
| P314-06 | 914 511 037 10 | [HingeBaseL. Front lid hinge from PET and used hinge photos. Check bolt spacing and pivot on the car.](../cad/ga/HoodDetail.step) | Study |
| P314-07 | 914 511 038 10 | [HingeBaseR. Front lid hinge from PET and used hinge photos. Check bolt spacing and pivot on the car.](../cad/ga/HoodDetail.step) | Study |
| P314-08 | 914 512 191 10 | [HingePinR HingePinL. Shoulder bolts with plain thread envelopes. Trial pivot only.](../cad/ga/HoodDetail.step) | Study |
| P314-09 | 914 511 163 10 | [AssistCoilR AssistCoilL. Pair of late front hood springs. Hook shape, turns, wire and preload unmeasured.](../cad/ga/Release.step) | Study |
| P314-10 | 914 511 901 10 | [SealNose SealBucketR SealBucketL SealStepR SealStepL SealSideR SealSideL SealCowl. One front sealing frame, eight runs. Lip and molded corner dimensions unmeasured.](../cad/ga/Gutter.step) | Study |
| P314-14 | 914 511 902 10 | [TankDivider. Front tank divider strip with a flange grip. Confirm profile and suffix.](../cad/ga/Gutter.step) | Study |
| P314-20 | 914 511 051 10 | [HoodCatch HoodCrosspin HoodPawl HoodRivet HoodCoil. Upper lock with pivoted safety lever, coil and crossbar. Lower lock and engagement unverified.](../cad/ga/HoodDetail.step) | Study |
| P314-22 | N 010 215 13 | [HoodScrewR HoodScrewL. M6 x 15 upper lock screws. Plain thread envelopes.](../cad/ga/HoodDetail.step) | Study |
| P314-28 | 900 027 014 01 | [HoodLockR HoodLockL. B6 split rings shown clamped. Confirm variant.](../cad/ga/HoodDetail.step) | Study |
| P314-34 | 900 151 006 09 | [HoodFlatR HoodFlatL. B6.4 upper lock washers. Thickness estimated.](../cad/ga/HoodDetail.step) | Study |
| P314-36 | 914 511 052 10 | [ReleaseCase ReleaseFork ReleaseLever ReleasePivot1 ReleasePivot2 ReleaseBridge ReleaseClamp ReleaseForkSpring ReleaseLeverSpring. Lower front lid lock subassembly. Image-derived pivot and slot layout. No verified engagement or body mounting.](../cad/ga/Release.step) | Study |
| P314-40 | 900 119 129 01 | [NoseBoltL NoseBoltR NoseBoltFoot. Three M6 x 12 socket-drive latch screws. Alternative to P314-38. Thread envelopes only.](../cad/ga/NosePanel.step) | Study |
| P314-42 | N 012 007 2 | [NoseRingL NoseRingR NoseRingFoot. A6 split rings at the three lower lock screws, compressed study.](../cad/ga/NosePanel.step) | Study |
| P314-46 | N 011 524 7 | [NoseFlatL NoseFlatR NoseFlatFoot. Plain washers at the lower latch slots, 6.4 mm bore.](../cad/ga/NosePanel.step) | Study |
| P315-07 | 914 511 091 10 | [ReleaseWire. Pull wire at the latch clamp. Dashboard end and overall length unverified. See cad/ga/FrontBay.step for BayWire alternate pull wire around the lamp well.](../cad/ga/Release.step) | Study |
| P315-08 | 914 511 231 10 | [ReleaseTube. Guide tube on the LHD routing trial. Also listed under P298-50. See cad/ga/FrontBay.step for BayTube alternate left guide bend around the lamp well.](../cad/ga/Release.step) | Study |
| P317-03 | 914 512 022 10 | [B13 Folded hatch with five unequal openings, returned lips, hinge channels and 32 louvres.](../cad/tail/Hatch.step) | Study |
| P317-08 | 914 504 013 10 | [B14 Centre screen with 1,207 diamond apertures. Flat strands and pitch estimated.](../cad/tail/Hatch.step) | Study |
| P317-10 | 914 504 111 10 | [B15 Leading grille edge protector. Cross-section inferred.](../cad/tail/Hatch.step) | Study |
| P317-16 | 914 504 011 10 | [B17L Left fixed grille. 80 pierced diamonds.](../cad/tail/Hatch.step) | Study |
| P317-18 | 914 504 012 10 | [B17R Right fixed grille. 80 pierced diamonds.](../cad/tail/Hatch.step) | Study |
| P317-20 | 914 504 107 10 | [B18L Left edge piping carried over from the chassis study.](../cad/tail/Hatch.step) | Study |
| P317-21 | 914 504 108 10 | [B18R Right edge piping carried over from the chassis study.](../cad/tail/Hatch.step) | Study |
| P317-45 | 914 512 155 10 | [LidHook Latch hook with curved throat. Receiver and engagement unverified.](../cad/tail/Hatch.step) | Study |
| P317-56 | 914 512 139 10 | [B21L Left slotted hinge leaf and pivot journals. Motion and pivot fit unverified.](../cad/tail/Hatch.step) | Study |
| P317-59 | 914 512 140 10 | [B21R Right slotted hinge leaf and pivot journals. Motion and pivot fit unverified.](../cad/tail/Hatch.step) | Study |
| P317-62 | 914 512 321 10 | [SpringL Left torsion bar for four-cylinder lid. Static wire path only.](../cad/tail/Hatch.step) | Study |
| P318-02 | 914 512 322 10 | [SpringR Right torsion bar for four-cylinder lid. Static wire path only.](../cad/tail/Hatch.step) | Study |
| P318-17 | 914 512 189 10 | [B19 Rain tray with tapered walls, pressed ribs and centre fixing well.](../cad/tail/Hatch.step) | Study |
| P318-25 | 914 559 231 10 | [B20L / B20R Paired barbed drain funnels relocated with the rain tray. Hoses omitted.](../cad/tail/Hatch.step) | Study |
| P320-03 | 914 512 001 10 | [E08 and E09 Rear trunk lid with compound crown and matching inner pressing. Image reference CAD. Verify against original parts. FitE08 in cad/ga/Skins.step belongs to the provisional BodyFit study.](../cad/rear/Deck.step) | Study |
| P320-07 | 914 512 191 10 | [R18L Rear lid shoulder bolt L · PET 803-10 item 3, plain shank  /  R18R Rear lid shoulder bolt R · PET 803-10 item 3, plain shank](../cad/rear.step) | Study |
| P321-38 | 914 512 263 11 | [Human reviewed CAD per project owner. Printables model 827644. Physical fit and catalog match unconfirmed.](../Stock%20parts/Mechanical/Trunk%20Roller%20Bushing/Trunk%20roller%20bearing.step) | CAD on file |
| P324-06 | 914 531 167 10 | [E03L Door skin with folded hems L · 804-00/1, skin region  /  E04L Pierced inner door pressing L · 804-00/1, five service openings and R08 winder pressing](../cad/exterior.step) | Study |
| P324-08 | 914 531 168 10 | [E03R Door skin with folded hems R · 804-00/1, skin region  /  E04R Pierced inner door pressing R · 804-00/1, five service openings and R08 winder pressing See cad/ga/BodyFit.FCStd for the revised station relative to the wheel centers.](../cad/exterior.step) | Study |
| P324-43 | 411 837 071 | [ReleaseCupL / ReleaseLeverL / ReleaseLockL / ReleasePivotL. Recess for inside release L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P324-44 | 411 837 072 | [ReleaseCupR / ReleaseLeverR / ReleaseLockR / ReleasePivotR. Recess for inside release R. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P325-61 | 914 531 813 11 | [G36L Outer door perimeter seal L · 804-00/33](../cad/glazing.step) | Study |
| P326-02 | 914 531 814 11 | [G36R Outer door perimeter seal R · 804-00/33](../cad/glazing.step) | Study |
| P326-04 | 914 531 821 10 | [G35L Inner door seal L · 804-00/34](../cad/glazing.step) | Study |
| P326-06 | 914 531 822 10 | [G35R Inner door seal R · 804-00/34](../cad/glazing.step) | Study |
| P326-17 |  | [G37L Forward sail seal L · 804-00/36, 1974 on](../cad/glazing.step) | Study |
| P326-23 |  | [G37R Forward sail seal R · 804-00/36, 1974 on](../cad/glazing.step) | Study |
| P329-06 | 914 542 043 10 | [G21L Winder mounting bridge L · 804-05/2, regulator subcomponent  /  G22L Pierced toothed sector L · 804-05/2, regulator subcomponent  /  G23L Long lift arm L · 804-05/2, regulator subcomponent  /  G24L Cross arm L · 804-05/2, regulator subcomponent  /  G25L Cross pivot L · 804-05/2, regulator subcomponent  /  G26L Sector pivot L · 804-05/2, regulator subcomponent  /  G27L Crank spindle and drive boss L · 804-05/2, regulator subcomponent  /  G28L Forward sash roller L · 804-05/2, regulator subcomponent  /  G29L Rear sash roller L · 804-05/2, regulator subcomponent  /  G30L Guide roller L · 804-05/2, regulator subcomponent](../cad/regulators.step) | Study |
| P329-07 | 914 542 044 10 | [G21R Winder mounting bridge R · 804-05/2, regulator subcomponent  /  G22R Pierced toothed sector R · 804-05/2, regulator subcomponent  /  G23R Long lift arm R · 804-05/2, regulator subcomponent  /  G24R Cross arm R · 804-05/2, regulator subcomponent  /  G25R Cross pivot R · 804-05/2, regulator subcomponent  /  G26R Sector pivot R · 804-05/2, regulator subcomponent  /  G27R Crank spindle and drive boss R · 804-05/2, regulator subcomponent  /  G28R Forward sash roller R · 804-05/2, regulator subcomponent  /  G29R Rear sash roller R · 804-05/2, regulator subcomponent  /  G30R Guide roller R · 804-05/2, regulator subcomponent](../cad/regulators.step) | Study |
| P329-08 | 914 542 185 10 | [G31L Fixed roller track L · 804-05/3](../cad/regulators.step) | Study |
| P329-09 | 914 542 186 10 | [G31R Fixed roller track R · 804-05/3](../cad/regulators.step) | Study |
| P329-12 | 914 531 957 10 | [G19L Outer window scraper L · 804-05/5  /  G19R Outer window scraper R · 804-05/5](../cad/glazing.step) | Study |
| P329-13 | 914 531 958 10 | [G18L Outer scraper retainer L · 804-05/6](../cad/glazing.step) | Study |
| P329-14 | 914 531 959 10 | [G18R Outer scraper retainer R · 804-05/6](../cad/glazing.step) | Study |
| P329-15 | 914 531 939 10 | [G20L Inner belt felt L · 804-05/7  /  G20R Inner belt felt R · 804-05/7](../cad/glazing.step) | Study |
| P329-19 | 321 837 581 | [G33L / WinderKnobL / G33R / WinderKnobR. Tapered window crank L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P329-21 | N 014 216 1 | [WinderScrewL / WinderScrewR. Countersunk crank retaining screw L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P329-23 | 111 837 595 | [G34L / G34R. Black crank rosette L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P331-46 | 914 542 013 11 | [G14L Divider guide L · 804-10/15](../cad/glazing.step) | Study |
| P331-48 | 914 542 014 11 | [G14R Divider guide R · 804-10/15](../cad/glazing.step) | Study |
| P331-50 | 914 542 029 12 | [G16L Rear guide L · 804-10/16](../cad/glazing.step) | Study |
| P331-52 | 914 542 030 12 | [G16R Rear guide R · 804-10/16](../cad/glazing.step) | Study |
| P331-54 | 914 542 161 12 | [G15L Front glass run L · 804-10/17  /  G15R Front glass run R · 804-10/17](../cad/glazing.step) | Study |
| P331-56 | 914 542 171 14 | [G17L Rear glass run L · 804-10/18  /  G17R Rear glass run R · 804-10/18](../cad/glazing.step) | Study |
| P334-02 | 914 542 023 10 | [G10L Fixed triangle L · 805-00/1, clear](../cad/glazing.step) | Study |
| P334-07 | 914 542 024 10 | [G10R Fixed triangle R · 805-00/1, clear](../cad/glazing.step) | Study |
| P334-12 | PCG 542 017 10 | [G13L Divider end cap L · 805-00/2  /  G13R Divider end cap R · 805-00/2](../cad/glazing.step) | Study |
| P334-27 | 914 541 101 10 | [G01 clear laminated windshield. Variable crown and rounded corners from photo study. Unmeasured.](../cad/windshield/Windshield.step) | Study |
| P334-30 |  | [G01 shared windshield envelope only. Variant and optical properties unverified.](../cad/windshield/Windshield.step) | Study |
| P334-43 | 914 541 213 11 | [G03L left upper and pillar moulding follows the revised windshield. Clip fit unknown.](../cad/windshield/Windshield.step) | Study |
| P334-47 | 914 541 214 11 | [G03R right upper and pillar moulding follows the revised windshield. Clip fit unknown.](../cad/windshield/Windshield.step) | Study |
| P334-49 | 914 541 215 10 | [G04 lower moulding follows the revised windshield bow. Cross-section estimated.](../cad/windshield/Windshield.step) | Study |
| P334-54 | 914 541 217 11 | [G05L and G05R lower joint sleeves. Cross-section and retention unverified.](../cad/windshield/Windshield.step) | Study |
| P334-58 | 914 541 219 11 | [G06 upper centre joint sleeve. Cross-section and retention unverified.](../cad/windshield/Windshield.step) | Study |
| P334-59 | 477 898 011 A | [G02 compressed butyl envelope. 8 mm cord reference, assumed 6.2 mm installed depth. Kit incomplete.](../cad/windshield/Windshield.step) | Study |
| P334-62 |  | [G08 Backlight bonding bead · 805-00, repair kit bead only](../cad/glazing.step) | Study |
| P335-06 | 914 545 103 10 | [G07 Clear rear window · 805-00/14, unheated](../cad/glazing.step) | Study |
| P335-11 | 914 541 907 10 | [G09L Rear setting block L · 805-00/15  /  G09R Rear setting block R · 805-00/15](../cad/glazing.step) | Study |
| P335-15 | 914 542 325 10 | [G12L Triangle setting rubber L · 805-00/17](../cad/glazing.step) | Study |
| P335-16 | 914 542 326 10 | [G12R Triangle setting rubber R · 805-00/17](../cad/glazing.step) | Study |
| P335-17 | 914 542 039 12 | [G11L Raised door window L · 805-00/18, late clear pane  /  G32L Glass clamp and sash rail L · 805-00/18, glass assembly subregion](../cad/glazing.step) | Study |
| P335-25 | 914 542 040 12 | [G11R Raised door window R · 805-00/18, late clear pane  /  G32R Glass clamp and sash rail R · 805-00/18, glass assembly subregion](../cad/glazing.step) | Study |
| P339-11 | 914 551 061 10 | [ToeBoard / PedalEdge1 / PedalEdge2. Driver pedal board with countersinks and arm slots. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P339-12 | 914 551 067 00 | [ClutchStop. Slotted clutch pedal travel stop. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P339-43 | 914 551 429 10 | [FootBlock. Passenger foot support insert. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits.](../cad/controls/Controls.step) | Study |
| P342-15 | 914 555 283 10 | [DoorBoardL / DoorSkinL / DoorRailL. Pierced door card backing L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P342-31 | 914 555 284 10 | [DoorBoardR / DoorSkinR / DoorRailR. Pierced door card backing R. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P342-51 | 914 555 021 11 | [MapBinL. Tapered storage box L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P342-56 | 914 555 025 10 | [MapRimL. Frame around storage box L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P342-63 | 914 555 027 10 | [MapLidL. Padded storage box lid L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P343-20 | 914 555 138 10 | [PassengerBinR. Sloping lower pocket R. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P343-24 | 914 555 087 10 | [DoorPullR. Passenger pull and arm pad R. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P350-23 | 914 521 382 10 | [Continuous fiberglass shell, five foam pieces and five cover panels. Scan-based trim and inferred shell. Seat rails and warning contact omitted. SeatShellL / SeatBackFoamL / SeatBackL / SeatWingAFoamL / SeatWingAL / SeatWingBFoamL / SeatWingBL / SeatHeadFoamL / SeatHeadL repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/fitments/Bucket.step) | Study |
| P351-34 | 914 521 381 12 | [Eleven-piece passenger seat based on the driver study. Confirm trim, dimensions and application. SeatShellR / SeatBackFoamR / SeatBackR / SeatWingAFoamR / SeatWingAR / SeatWingBFoamR / SeatWingBR / SeatHeadFoamR / SeatHeadR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/fitments/Bucket.step) | Study |
| P352-47 | 914 521 333 12 | [Removable seat cushion with separate foam and wrapped upholstery. Warning contact omitted. SeatBaseFoamL / SeatBaseL / SeatBaseFoamR / SeatBaseR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/fitments/Bucket.step) | Study |
| P353-61 | 914 521 030 10 | [OuterSliderL / InnerSliderR. Upper seat rail, outer runner L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. OuterSliderL / InnerSliderR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P353-62 | 914 521 029 10 | [InnerSliderL / OuterSliderR. Upper seat rail, inner runner L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. InnerSliderL / OuterSliderR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P354-14 | 914 521 031 11 | [InnerLowerL / OuterLowerL / SeatTie1L / SeatTie2L. Tilt frame inner runner L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. InnerLowerL / OuterLowerL / SeatTie1L / SeatTie2L repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P354-24 | 914 521 074 11 | [InnerLowerR / OuterLowerR / SeatTie1R / SeatTie2R. Tilt frame inner runner R. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. InnerLowerR / OuterLowerR / SeatTie1R / SeatTie2R repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P354-35 | 914 521 217 10 | [HeightSectorL / HeightSectorR. Notched seat height sector L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. HeightSectorL / HeightSectorR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P355-46 | 914 521 287 10 | [SeatLatchL. Seat adjuster actuating shaft L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. SeatLatchL repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P355-51 | 914 521 206 10 | [SeatLatchR. Seat adjuster actuating shaft R. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. SeatLatchR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P355-56 | 914 521 249 10 | [SeatGripL / SeatGripR. Seat adjuster grip L. Image reference study. Shared rows include assembly details. See cad/controls for sources and limits. SeatGripL / SeatGripR repositioned in cad/ga/CabinDrive.FCStd for the static cabin study. See cad/ga/tub-placement.json.](../cad/controls/Controls.step) | Study |
| P358-11 | 914 552 042 11 | [DashFacing / DashBead / BeltLamp. Switch and heater fascia with column cutout. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P358-12 | 914 552 089 12 | [GloveFace. Glove compartment facing. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P358-25 | 914 552 444 10 | [RadioBlank. Removable radio delete plate. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P358-34 | 914 731 039 10 | [L23L Mirror foot and pivot arm L · 809-00/7, late stem  /  L24L Pressed mirror housing L · 809-00/7, ruled shoulder sections  /  L25L Glass retaining lip L · 809-00/7, black insert  /  L26L Flat mirror glass L · 809-00/7, driver](../cad/lighting.step) | Study |
| P358-35 | 914 731 040 10 | [L23R Mirror foot and pivot arm R · 809-00/7, late stem  /  L24R Pressed mirror housing R · 809-00/7, ruled shoulder sections  /  L25R Glass retaining lip R · 809-00/7, black insert  /  L26R Convex mirror glass R · 809-00/7, optional, radius unknown](../cad/lighting.step) | Study |
| P358-37 | 914 731 116 10 | [L22L Mirror base pad L · 809-00/8, second pad for optional RH mirror  /  L22R Mirror base pad R · 809-00/8, second pad for optional RH mirror](../cad/lighting.step) | Study |
| P358-48 | 914 552 022 11 | [DashShelf / DashCarrier. Upper shelf with twin defrost slots. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P358-51 | 914 552 202 10 | [DialPlate. Flanged three-instrument panel. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P358-52 | 914 552 263 10 | [DashStrip. Windshield to dash strip following U04. Crown, jaws and end cuts are photo estimates. No compression data.](../cad/ga/DashSeal.step) | Study |
| P359-11 | 914 552 041 12 | [KneeRoll. Lower knee pad with upswept end cheeks. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P359-31 | 914 552 075 10 | [DashAsh. Hollow pull-out ashtray with padded front. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P359-35 | 914 552 031 12 | [CrashPad. Closed windshield face, blind instrument recess and rolled driver edge. See cad/cabin/sightlines.json and cad/ga/DashFit.FCStd for the windshield study. Profile and clearances are estimates.](../cad/cabin/Cabin.step) | Study |
| P361-21 | 914 552 556 10 | [GloveBarrel. Slotted glove compartment lock barrel. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P361-47 | 914 552 051 11 | [GloveDoor. Glove compartment lid. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P361-51 | 914 552 086 10 | [GlovePull. Return handle with tapped-hole pilots. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P361-57 | 914 552 501 11 | [GloveBin. Glove compartment liner with rounded back. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P364-08 | 914 559 103 10 | [G44 Rear targa bright strip · 810-00/1](../cad/glazing.step) | Study |
| P364-14 |  | [G41L Curved sail moulding L · 810-00/3, optional anodised](../cad/glazing.step) | Study |
| P364-18 |  | [G41R Curved sail moulding R · 810-00/3, optional anodised](../cad/glazing.step) | Study |
| P364-49 |  | [G42L Sail base moulding L · 810-00/13](../cad/glazing.step) | Study |
| P364-51 |  | [G42R Sail base moulding R · 810-00/13](../cad/glazing.step) | Study |
| P364-63 | 914 559 257 10 | [B04L left horn grille with ten openings, no auxiliary lamp. Photo study, placement and dimensions unverified.](../cad/fenders/Bumper.step) | Study |
| P365-08 | 914 559 258 10 | [B04R right horn grille with ten openings, no auxiliary lamp. Photo study, placement and dimensions unverified.](../cad/fenders/Bumper.step) | Study |
| P365-18 | 901 559 902 00 | [LetterP / O / R / S / C / H / E Seven separate chrome-finish letters with paired rear pins. Shared kit number, spacing inferred.](../cad/tail/Hatch.step) | Study |
| P366-13 |  | [G43 Targa bar covering · 810-00/39](../cad/glazing.step) | Study |
| P366-16 |  | [G40L Textured sail facing L · 810-00/40](../cad/glazing.step) | Study |
| P366-18 |  | [G40R Textured sail facing R · 810-00/40](../cad/glazing.step) | Study |
| P368-07 | 914 563 901 11 | [E10 Late removable targa roof. Crowned shell, drip rails and latch seats. No latch hardware. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P368-15 | 914 563 321 13 | [E11 Recessed roof lining. EC listing. Recess and padding estimated. Confirm GA applicability. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P368-38 | 914 563 039 10 | [G38 header and G45L/G45R post sections of ONE 1974-on main seal. Hollow profile and corner transition estimated.](../cad/windshield/Windshield.step) | Study |
| P368-57 |  | [G39 Rear targa gasket with side returns. The workshop supplement identifies 914 563 077 11. Contact profile and compression unmeasured. Image reference CAD.](../cad/targa/Targa.step) | Study |
| P369-02 | 914 563 203 10 | [E14L Rear roof seal retaining strip L. Rear seal retaining strip. Split and drilling pattern estimated. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P369-06 | 914 563 204 10 | [E14R Rear roof seal retaining strip R. Rear seal retaining strip. Split and drilling pattern estimated. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P369-15 | 914 531 865 10 | [E12L Upper window seal channel L. Window seal channel with four screw seats. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P369-16 | 914 531 866 10 | [E12R Upper window seal channel R. Window seal channel with four screw seats. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P369-25 | 914 531 185 10 | [E13L Targa top to window seal L. Hollow wiping seal. Compression unknown. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P369-27 | 914 531 186 10 | [E13R Targa top to window seal R. Hollow wiping seal. Compression unknown. Image reference CAD. Fit unverified.](../cad/targa/Targa.step) | Study |
| P369-55 | 914 531 823 11 | [PostRailL left seal retaining strip. Section, length and countersunk screw pattern estimated.](../cad/windshield/Windshield.step) | Study |
| P369-59 | 914 531 824 11 | [PostRailR right seal retaining strip. Section, length and countersunk screw pattern estimated.](../cad/windshield/Windshield.step) | Study |
| P376-06 | 914 571 907 00 | [AirBox. Tapered inlet trough with paired drain stubs (one box shown, catalog quantity 6 unresolved). US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-07 | 914 571 905 10 | [AirClip1, AirClip2, AirClip3, AirClip4, AirClip5, AirClip6. Trough spring clip. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-10 | 914 571 129 10 | [AirSeal. Late inlet perimeter seal. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-12 | 914 571 131 10 | [AirScreen. Removable slotted intake grille. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-20 |  | [RainShort. 75 mm cut length (P376-19). US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P376-21 | PCG 571 900 00 | [RainCross. Right drain and cross hose. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P376-22 | 914 571 153 10 | [RainTee. Three-way drain junction. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P376-25 |  | [RainTail. 400 mm cut length (P376-24). US 1974 image and catalog study. Confirm dimensions and fit on the car. Left drop toward the steering recess. Exit unverified.](../cad/ga/FrontCircuits.step) | Study |
| P376-26 | 911 571 018 00 | [AirScroll. Twin outlet centrifugal fan housing (see P376-37 for the motor and wheel). US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-31 | 901 571 922 00 | [AirRing. Fan inlet sealing ring. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-37 | 911 571 320 32 | [AirWheel, AirMotor. Motor and fan wheel. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P376-57 | 914 571 123 10 | [FlapDuctL, FlapDuctR. Blower to control box ducts. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P376-58 | 914 571 149 10 | [FlapCaseL, FlapVaneL, FlapLeverL, FlapTabL. Left control box with flap and cable bracket. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P376-59 | 914 571 150 10 | [FlapCaseR, FlapVaneR, FlapLeverR, FlapTabR. Right control box with flap and cable bracket. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P377-21 | 914 613 134 11 | [ClimateEdge / ClimateFace / Slider1 / Slider2 / Slider3 / ColdBand / HeatBand. Heater bezel. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P379-06 | 914 572 045 11 | [DemistL. Windscreen demister outlet lip L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P379-07 | 914 572 046 11 | [DemistR. Windscreen demister outlet lip R. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P379-14 | 914 572 039 11 | [OutletL / VanesL / OutletR / VanesR. End air nozzle housing L. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P387-24 | 039 906 051 | [MapBody, MapSocket, MapPin1, MapPin2, MapPin3, MapPin4, MapBobbin, MapWinding1, MapWinding2, MapCore, MapCell1, MapCell2, MapCover, MapPlate, MapDiaphragm, MapStop, MapRivet1, MapRivet2, MapRivet3, MapRivet4. Bosch 043 sensor. Internal assembly based on published cutaway. Mount location provisional.](../cad/ga/VacuumUnits.step) | Study |
| P394-05 | 022 905 115 A | [SparkCan, SparkHead, SparkHT, SparkStud1, SparkNut1, SparkTab1, SparkStud15, SparkNut15, SparkTab15. GA 12 V coil study. Trial 55 mm can. Verify production range and bracket.](../cad/ga/Ignition.step) | Study |
| P394-17 | 021 905 119 | [SparkBand. Split steel coil strap. Verify ear spacing and mounting face.](../cad/ga/Ignition.step) | Study |
| P394-60 | 039 905 205 A | [DistBody, DistShaft, DistPlate, DistCam, DistRotor, DistStrip. GA 039 905 205 A. Housing, dog, shaft and rotor share the parent reference. Stem intersects the current RH tin. Verify drive axis and timing.](../cad/ga/Ignition.step) | Study |
| P395-12 | 113 905 207 C | [DistTower1, DistTower4, DistTower3, DistTower2, DistTower0, DistCap, DistBrush. Five towers on an estimated 65 mm cap. Check socket depth and rotor gap.](../cad/ga/Ignition.step) | Study |
| P395-47 | 021 905 250 | [DistClamp. Split clamp with adjustment slot. Verify pivot location and angle.](../cad/ga/Ignition.step) | Study |
| P395-49 | 111 905 261 | [DistSeal. Trial sealing ring and groove. Verify cross section.](../cad/ga/Ignition.step) | Study |
| P396-13 | 039 905 271 | [DistCell. Advance and retard ports on the dual unit. Check clocking and linkage. See cad/ga/VacuumLines.step for VacLine11. Alternate late 1974 vacuum routing. Verify hose stock and port locations.](../cad/ga/Ignition.step) | Study |
| P396-19 | 311 905 295 C | [DistCondenser. Trial condenser can and insulator. Verify the mounting tab and wire.](../cad/ga/Ignition.step) | Study |
| P396-34 | 311 905 301 | [DistTrigger, DistContact1, DistContact2, DistContact3. D-Jet sender outline and three contacts. Verify connector and cam clearance.](../cad/ga/Ignition.step) | Study |
| P396-38 | 111 905 265 | [DistClipF, DistClipA. Formed cap clips. Check front clip against the fuel return.](../cad/ga/Ignition.step) | Study |
| P396-56 | N 017 812 16 | [FireShell1, FireWasher1, FireInsulator1, FireCenter1, FireGround1, FireTerminal1, FireShell2, FireWasher2, FireInsulator2, FireCenter2, FireGround2, FireTerminal2, FireShell3, FireWasher3, FireInsulator3, FireCenter3, FireGround3, FireTerminal3, FireShell4, FireWasher4, FireInsulator4, FireCenter4, FireGround4, FireTerminal4. Four GA plug sections. M14 x 1.25 nominal, 19 mm reach, 20.8 hex. Verify plug type, terminal, bore axes and installed gap.](../cad/ga/SparkPlugs.step) | Study |
| P396-59 | 900 612 001 00 | [HTCable1, HTCable4, HTCable3, HTCable2, HTCable0. Five leads in trial 7 mm stock. Do not use routed lengths to cut cable. See cad/ga/SparkPlugs.step for FireWire1, FireWire2, FireWire3, FireWire4. Inclined plug comparison in PlugReview.FCStd. Verify on car. See cad/ga/BankLeads.step for GAPathWire1, GAPathWire2, GAPathWire3, GAPathWire4. BankService.FCStd fits the revised cylinder banks. Verify against original GA parts.](../cad/ga/PlugLeads.step) | Study |
| P397-02 | 111 905 427 | [HTPin1, HTPin4, HTPin3, HTPin2, HTPin0, HTEnd0. Six trial cable terminals. Confirm suppression type and crimp.](../cad/ga/PlugLeads.step) | Study |
| P397-06 | 311 905 429 A | [HTBoot0. Coil boot. Trial section on the high tension tower.](../cad/ga/PlugLeads.step) | Study |
| P397-09 |  | [HTCap1, HTCap4, HTCap3, HTCap2, HTCap0. Distributor boot set. PET number blank. Verify the lip and cable grip.](../cad/ga/PlugLeads.step) | Study |
| P397-12 | 311 905 443 | [HTSeal1, HTSeal4, HTSeal3, HTSeal2. Water caps at the cooling tin holes. Seat profiles await measurement. See cad/ga/SparkPlugs.step for FireSeal1, FireSeal2, FireSeal3, FireSeal4. Inclined plug comparison in PlugReview.FCStd. Verify on car.](../cad/ga/PlugLeads.step) | Study |
| P397-15 | 113 035 255 A | [HTPlug1, HTPlug3. 62 mm connectors at cylinders 1 and 3. Verify plug axes and insertion. See cad/ga/SparkPlugs.step for FireEnd1, FireEnd3. Inclined plug comparison in PlugReview.FCStd. Verify on car.](../cad/ga/PlugLeads.step) | Study |
| P397-19 |  | [HTPlug4, HTPlug2. Unnumbered connector option shown at 2 and 4. Confirm length and application. See cad/ga/SparkPlugs.step for FireEnd2, FireEnd4. Inclined plug comparison in PlugReview.FCStd. Verify on car.](../cad/ga/PlugLeads.step) | Study |
| P416-35 | 914 613 414 15 | [LightNut / LightPull / LightInsert. Headlamps switch ferrule. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P416-52 | 411 953 245 A | [HazardNut / HazardPull / HazardInsert. Hazard switch ferrule. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P417-15 | 111 953 245 E | [AuxNut / AuxPull / AuxInsert. Auxiliary switch switch ferrule. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P417-17 | 411 941 543 C | [FogNut / FogPull / FogInsert. Fog lamps switch ferrule. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P417-40 | PCG 652 104 11 | [LighterNut / LighterPull / LighterInsert. Lighter switch ferrule. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P421-10 | 901 741 801 00 | [FuelSender. Tubular fuel level sender. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P421-12 | 477 919 133 | [FuelSenderSeal. Five-hole sender seal. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P421-13 | N 011 556 2 | [FuelSenderWasher1, FuelSenderWasher2, FuelSenderWasher3, FuelSenderWasher4, FuelSenderWasher5. Sender 5.3 washer. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P421-15 | N 010 207 6 | [FuelSenderFix1, FuelSenderFix2, FuelSenderFix3, FuelSenderFix4, FuelSenderFix5. Sender M5 x 12 screw. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/FuelTank.step) | Study |
| P428-02 | 914 613 306 17 | [SwitchShell Switch housing and lock boss. No wiring or ignition internals.](../cad/axle/FrontAxle.step) | Study |
| P428-08 | 914 613 913 14 | [SignalLever Turn signal lever. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P428-09 | 914 613 915 14 | [WiperLever Wiper lever. Static model. Check dimensions and application.](../cad/axle/FrontAxle.step) | Study |
| P435-09 | 914 628 020 13 | [WipeMotor. Wiper motor and reduction gear. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-10 | 914 628 011 20 | [WipeLeverL, WipeLeverR, WipeFrame, WipeCrank, WipeRod, WipeTie. Wiper drive subassembly. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-18 | 914 628 313 10 | [SweepHeadL, SweepArmL. Driver arm and pivot head. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/WiperSweep.step) | Study |
| P435-29 | 914 628 314 10 | [SweepHeadR, SweepArmR. Passenger arm and pivot head. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/WiperSweep.step) | Study |
| P435-40 | 914 628 311 10 | [SweepLipL, SweepBridgeL, SweepLipR, SweepBridgeR. Two 350 mm blade assemblies. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/WiperSweep.step) | Study |
| P435-42 | 901 628 922 00 | [WipeLowerL, WipeUpperL, WipeLowerR, WipeUpperR. Upper and lower spindle flange washers. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-44 | 901 628 923 01 | [WipeSeatL, WipeSeatR. Lower spindle grommet. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-45 | 901 628 924 00 | [WipeGrommetL, WipeGrommetR. Upper spindle grommet. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-46 | 901 628 925 00 | [WipeNutL, WipeNutR. Spindle clamping nut. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-47 | 901 628 926 00 | [WipeCapL, WipeCapR. Spindle weather cap. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P435-48 | 901 628 927 00 | [SweepLockL, SweepLockR. Split washers. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/WiperSweep.step) | Study |
| P436-03 | 901 628 341 00 | [SweepNutL, SweepNutR. Cap nuts. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/WiperSweep.step) | Study |
| P440-02 | 914 628 075 12 | [WashTank, WashCap. Pressure bottle and cap. US 1974 photo and catalog study. Verify dimensions and fit on the car.](../cad/ga/CowlServices.step) | Study |
| P440-14 | 914 628 203 11 | [JetTipL, JetTipR. Black nozzles from 47429 02454. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P440-19 | 914 628 433 00 | [JetValve. Late three-way valve, external housing and drillings only. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P440-23 | 914 628 022 10 | [JetAir. Pressure cap line. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P440-25 | 914 628 021 10 | [JetSpare. Pressure hose toward spare wheel. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P440-28 | 914 628 901 11 | [JetBranchL, JetBranchR, JetSwitch, JetSupply. Delivery and return branches up to the column. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P440-29 | 113 955 481 | [JetUnion. Bottle outlet ferrule. US 1974 image and catalog study. Confirm dimensions and fit on the car.](../cad/ga/FrontCircuits.step) | Study |
| P444-16 | 914 631 011 10 | [LiftL03L. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/ga/LampMount.step) | Study |
| P444-18 | 914 631 012 10 | [LiftL03R. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/ga/LampMount.step) | Study |
| P444-24 | 914 750 131 10 | [E07L moving lamp cover and L05L carrier. Verify catalog breakdown separately from fixed brow. See cad/ga/LampMount.step for LiftL05L. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/master/README.md) | Study |
| P444-26 | 914 750 132 10 | [E07R moving lamp cover and L05R carrier. Verify catalog breakdown separately from fixed brow. See cad/ga/LampMount.step for LiftL05R. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/master/README.md) | Study |
| P444-34 |  | [LiftOuterPinR LiftOuterPinL LiftOuterBushR LiftOuterBushL. Two-hole pivot and bushing. Late catalog number absent.](../cad/ga/LampMount.step) | Study |
| P444-38 |  | [LiftInnerPinR LiftInnerPinL LiftInnerBushR LiftInnerBushL. Three-hole pivot and bushing. Late catalog number absent.](../cad/ga/LampMount.step) | Study |
| P444-40 | 914 750 167 10 | [LiftOuterPlateR LiftOuterPlateL. Outer backing plate, PET 905-00/8. Verify pitch.](../cad/ga/LampMount.step) | Study |
| P444-42 | 914 750 169 10 | [LiftInnerPlateR LiftInnerPlateL. Inner backing plate, PET 905-00/9. Verify pitch.](../cad/ga/LampMount.step) | Study |
| P444-44 | N 014 750 3 | [LiftInnerScrew1R LiftInnerScrew1L LiftInnerScrew2R LiftInnerScrew2L LiftInnerScrew3R LiftInnerScrew3L LiftOuterScrew1R LiftOuterScrew1L LiftOuterScrew2R LiftOuterScrew2L. Trial 905-00/10 M6 x 10 set. Confirm suffix against alternate P444-46.](../cad/ga/LampMount.step) | Study |
| P444-48 | 900 114 002 02 | [LiftInnerWasher1R LiftInnerWasher1L LiftInnerWasher2R LiftInnerWasher2L LiftInnerWasher3R LiftInnerWasher3L LiftOuterWasher1R LiftOuterWasher1L LiftOuterWasher2R LiftOuterWasher2L. J6.4 toothed washers. Tooth form estimated.](../cad/ga/LampMount.step) | Study |
| P444-58 | 111 941 261 B | [LiftL01R LiftL01L. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/ga/LampMount.step) | Study |
| P445-13 | 914 031 107 20 | [LiftL02R LiftL02L. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/ga/LampMount.step) | Study |
| P445-19 | 914 750 225 11 | [LiftL04L. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/ga/LampMount.step) | Study |
| P445-20 | 914 750 226 11 | [LiftL04R. Revised sealed beam assembly. Trial carrier and pivot coordinates.](../cad/ga/LampMount.step) | Study |
| P445-32 | 914 750 185 11 | [L07L Headlight push rod L · 905-00/25  /  L07R Headlight push rod R · 905-00/25](../cad/headlights-closed.step) | Study |
| P445-33 | 914 750 189 10 | [L08L Rod sleeve lower L · 905-00/26  /  L08R Rod sleeve lower R · 905-00/26  /  L09L Rod sleeve upper L · 905-00/26  /  L09R Rod sleeve upper R · 905-00/26](../cad/headlights-closed.step) | Study |
| P445-41 | 914 624 113 11 | [L12R Lift motor and gearbox R · 905-00/29, exterior envelope](../cad/headlights-closed.step) | Study |
| P445-44 | 914 624 114 11 | [L12L Lift motor and gearbox L · 905-00/29, exterior envelope](../cad/headlights-closed.step) | Study |
| P445-47 | 914 624 115 00 | [L06L Output crank L · 905-00/30  /  L06R Output crank R · 905-00/30](../cad/headlights-closed.step) | Study |
| P445-53 | 914 624 117 00 | [L13L Manual lift knob L · 905-00/33  /  L13R Manual lift knob R · 905-00/33](../cad/headlights-closed.step) | Study |
| P450-02 | 914 631 401 11 | [L14L and L14R front signal pans. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P450-03 | 914 631 934 11 | [L15L and L15R domed US indicator lenses with internal prism ribs. Estimated curvature, no optical validation.](../cad/fitments/Signals.step) | Study |
| P450-04 | 914 631 957 10 | [L16L and L16R gaskets. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P450-20 | 914 631 405 00 | [L17L left marker base. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P450-21 | 914 631 408 00 | [L17R right marker base. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P450-22 |  | [L18L left marker lens. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P450-23 | 914 631 946 00 | [L18R right marker lens. Front fender photo study. Mounting and catalog assignment provisional.](../cad/fenders/FrontSet.step) | Study |
| P450-31 | 914 631 403 14 | [L19L Rear lamp housing and dividers L · 905-05/17, four studs](../cad/lighting.step) | Study |
| P450-32 | 914 631 404 14 | [L19R Rear lamp housing and dividers R · 905-05/17, four studs](../cad/lighting.step) | Study |
| P450-33 | 914 631 939 11 | [L20L Reverse lens zone L · 905-05/18, clear inboard section  /  L21L US wraparound red lens L · 905-05/18, red outboard section](../cad/lighting.step) | Study |
| P450-34 | 914 631 940 11 | [L20R Reverse lens zone R · 905-05/18, clear inboard section  /  L21R US wraparound red lens R · 905-05/18, red outboard section](../cad/lighting.step) | Study |
| P454-06 | 914 641 101 50 | [CombiCan / CombiRim / CombiLens / CombiDial / CombiScale / CombiNeedle1 / CombiHub1 / CombiNeedle2 / CombiHub2. Fuel and oil temperature case. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P454-17 | 911 641 902 00 | [CombiRubber / SpeedRubber. Fuel and oil temperature grooved mounting ring. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P454-22 | 914 641 302 12 | [TachCan / TachRim / TachLens / TachDial / TachScale / TachRedline / TachNeedle / TachHub. 7000 rpm tachometer case. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P454-30 | 911 641 903 00 | [TachRubber. 7000 rpm tachometer grooved mounting ring. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |
| P455-14 | 914 641 505 30 | [SpeedCan / SpeedRim / SpeedLens / SpeedDial / SpeedScale / SpeedNeedle / SpeedHub. 150 mph speedometer case. Image reference study. Shared assembly rows include detail geometry. See cad/cabin for evidence and fit limits.](../cad/cabin/Cabin.step) | Study |

## Supplemental studies

These entries cover repair regions, hardware kits and panels awaiting confirmation of a catalog number. They are excluded from the PET totals.

| ID | Study | CAD members | Survey note |
|---|---|---|---|
| S01 | [Front cabin floor repair section](../cad/center.step) | C01 | Part of the combined floor in PET. Check pedal recess and drain centers. See TubC01 in cad/ga/Tub.step. |
| S02 | [Rear cabin floor repair section](../cad/center.step) | C02 | Verify actual overlap with the front half and aft edge contour. See TubC02 in cad/ga/Tub.step. |
| S03 | [Floor hinge support brackets](../cad/center.step) | C14LI C14LO C14RI C14RO | Count per RD kit H. Check handedness and spacing. The alternative seat frame in cad/ga/CabinDrive.FCStd moves forward 135 mm. |
| S04 | [Seat hinges](../cad/center.step) | C15LI C15LO C15RI C15RO C16LI C16LO C16RI C16RO C17LI C17LO C17RI C17RO | Count per RD kit H. Record pin axis and travel. The alternative seat frame in cad/ga/CabinDrive.FCStd moves forward 135 mm. |
| S05 | [Seat reinforcements, kit units](../cad/center.step) | C13LI C13LO C13RI C13RO | Kit H lists two units. Two strips assumed per unit. Verify against a car. The alternative seat frame in cad/ga/CabinDrive.FCStd moves forward 135 mm. |
| S16 | [Jack opening caps](../cad/rockers/Rockers.step) | B12L B12R | Same pair as P302-25. Verify latch and aperture against the accessory listing. |
| S22 | [Rear trunk repair section](../cad/rear.step) | R02 | Non-additive area of the US pan. Compare the repair boundaries and rear reinforcement. |
| S23 | [Front trunk repair section](../cad/front.step) | F01 | Front region only. Confirm interface with the center floor and nose. See F11 and F12 for the towing lug study. |
| S24 | [Spare wheel hold-down bridge](../cad/front.step) | F02 | Estimate from repair part photo. Verify thread and center height. BayF02 and BayF02N in cad/ga/FrontBay.step follow the trial spare recess. StowBridge StowNut StowCup StowBolt in cad/ga/SpareFit.step represent the revised installation. Retainer details unconfirmed. |
| S25 | [Front fender left, US narrow body](../cad/fenders/FenderL.step) | E01L | Confirm the 1974 service number. The catalog restricts P301-33 to earlier model codes. Master spline wing with a raised indicator ramp and rolled arch. Verify contour and aperture locations on the car. FitE01L in cad/ga/Skins.step belongs to the provisional BodyFit study. |
| S26 | [Front fender right, US narrow body](../cad/fenders/FenderR.step) | E01R | Confirm the 1974 service number. The catalog restricts P301-41 to earlier model codes. Master spline wing with a raised indicator ramp and rolled arch. Verify contour and aperture locations on the car. FitE01R in cad/ga/Skins.step belongs to the provisional BodyFit study. |

## Illustration checklist

The page links point to the first table page for each illustration in the US catalog. For the drawing, go back one page.

| Plate | Page | Subject | Working lines | Outside |
|---|---:|---|---:|---:|
| 001-00 | [13](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=13) | Tool · Jack | 11 | 98 |
| 001-05 | [19](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=19) | Stickers · Badge | 9 | 27 |
| 002-00 | [23](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=23) | Snow chains · Ski rack | 3 | 0 |
| 101-05 | [25](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=25) | Crankcase · Left | 0 | 61 |
| 101-10 | [28](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=28) | Crankcase · Right | 0 | 61 |
| 102-00 | [31](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=31) | Crankshaft | 0 | 84 |
| 103-00 | [36](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=36) | Cylinder head · Cylinder with piston | 0 | 42 |
| 103-05 | [39](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=39) | Chain case · Camshaft housing | 0 | 51 |
| 103-10 | [43](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=43) | Valve control · Left | 0 | 62 |
| 103-15 | [46](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=46) | Valve control · Right | 0 | 65 |
| 104-00 | [50](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=50) | Engine lubrication | 0 | 68 |
| 104-05 | [54](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=54) | Oil supply · for | 0 | 38 |
| 105-00 | [57](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=57) | Air cooling | 0 | 20 |
| 105-05 | [59](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=59) | Air guide | 0 | 25 |
| 105-10 | [61](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=61) | Engine cover · Air guide | 0 | 17 |
| 106-00 | [63](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=63) | Air cleaner system | 0 | 16 |
| 107-00 | [65](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=65) | Carburettor | 0 | 61 |
| 107-05 | [68](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=68) | Carburettor · Repair material | 0 | 85 |
| 107-20 | [72](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=72) | Vacuum system · for | 0 | 23 |
| 111-00 | [74](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=74) | Replacement engine · Complete | 7 | 15 |
| 111-05 | [77](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=77) | Crankcase | 84 | 5 |
| 112-00 | [83](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=83) | Crankshaft | 62 | 1 |
| 112-05 | [87](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=87) | Cylinder with piston | 7 | 6 |
| 113-00 | [89](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=89) | Cylinder head | 33 | 8 |
| 113-05 | [92](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=92) | Camshaft · Valves | 31 | 8 |
| 114-00 | [96](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=96) | Engine lubrication · Oil pump | 32 | 1 |
| 114-05 | [99](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=99) | Engine lubrication · Filler neck | 31 | 1 |
| 114-10 | [102](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=102) | Engine lubrication · Oil cooler | 17 | 0 |
| 115-00 | [104](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=104) | Air cooling | 37 | 12 |
| 115-05 | [107](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=107) | Engine cover · Air guide | 39 | 13 |
| 115-10 | [111](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=111) | Cooling air control | 27 | 0 |
| 116-00 | [113](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=113) | Air cleaner | 0 | 19 |
| 116-05 | [115](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=115) | Air cleaner | 40 | 22 |
| 117-05 | [119](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=119) | Intake connection · Intake pipe | 0 | 28 |
| 117-10 | [121](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=121) | Injection system | 92 | 27 |
| 117-15 | [126](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=126) | Injection system | 20 | 16 |
| 118-00 | [129](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=129) | Exhaust gas recirculation · Air injection | 0 | 66 |
| 119-00 | [132](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=132) | Engine carrier | 19 | 11 |
| 198-00 | [134](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=134) | Gasket set · Repair kits | 184 | 8 |
| 201-00 | [144](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=144) | Fuel tank | 0 | 78 |
| 201-05 | [148](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=148) | Fuel tank | 64 | 8 |
| 201-10 | [152](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=152) | Fuel line | 63 | 30 |
| 201-15 | [156](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=156) | Fuel line | 0 | 34 |
| 202-00 | [158](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=158) | Exhaust system · Heating air supply | 0 | 58 |
| 202-05 | [161](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=161) | Exhaust system · Exhaust silencer | 20 | 25 |
| 202-10 | [165](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=165) | Emission control | 0 | 21 |
| 202-15 | [167](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=167) | Exhaust system · Heat exchanger | 60 | 33 |
| 298-00 | [172](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=172) | Gasket set | 20 | 0 |
| 301-00 | [174](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=174) | Clutch | 0 | 5 |
| 301-05 | [176](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=176) | Clutch | 8 | 0 |
| 301-10 | [178](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=178) | Clutch release | 13 | 0 |
| 302-00 | [180](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=180) | Replacement transmission · Transmission case | 60 | 14 |
| 302-05 | [184](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=184) | Transmission cover · Transmission suspension | 33 | 17 |
| 303-00 | [187](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=187) | Gear wheel sets · for | 6 | 3 |
| 303-05 | [189](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=189) | Gears and shafts · Gear wheel sets | 53 | 1 |
| 304-00 | [192](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=192) | Shift rods · shift forks | 0 | 26 |
| 304-05 | [194](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=194) | Shift rods · shift forks | 30 | 0 |
| 305-00 | [197](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=197) | Differential · Manual transmission | 34 | 5 |
| 305-05 | [200](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=200) | Limited-slip differential | 34 | 0 |
| 307-00 | [202](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=202) | Clutch release | 0 | 33 |
| 307-05 | [204](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=204) | Converter · Converter housing | 0 | 46 |
| 308-00 | [207](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=207) | Transmission case | 0 | 105 |
| 309-00 | [212](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=212) | Gear wheel sets | 0 | 5 |
| 309-05 | [214](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=214) | Gears and shafts · Gear wheel sets | 0 | 50 |
| 310-00 | [217](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=217) | Shift rods · shift forks | 0 | 56 |
| 398-00 | [220](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=220) | Gasket set | 37 | 1 |
| 401-00 | [223](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=223) | Front axle · Stabiliser | 49 | 6 |
| 402-00 | [226](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=226) | Shock absorber strut · Lubricants | 47 | 26 |
| 403-00 | [230](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=230) | Steering gear · Steering linkage | 42 | 22 |
| 403-05 | [233](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=233) | Steering shaft · Steering wheel | 0 | 36 |
| 403-07 | [236](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=236) | Steering shaft · Steering wheel | 0 | 21 |
| 403-10 | [238](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=238) | Steering shaft · Steering wheel | 20 | 3 |
| 403-15 | [240](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=240) | Steering gear · Repair material | 30 | 0 |
| 501-00 | [242](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=242) | Rear axle | 37 | 12 |
| 502-00 | [245](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=245) | Vibration damper · Stabiliser | 35 | 5 |
| 601-00 | [248](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=248) | Wheels | 0 | 36 |
| 601-05 | [251](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=251) | Wheels | 29 | 5 |
| 602-00 | [254](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=254) | Disc brake · Front | 20 | 44 |
| 603-00 | [258](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=258) | Disc brake · Rear | 31 | 14 |
| 604-00 | [261](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=261) | Brake fluid reservoir · Brake master cylinder | 32 | 7 |
| 604-05 | [264](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=264) | Brake lines | 44 | 26 |
| 698-00 | [268](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=268) | Repair kits | 24 | 5 |
| 701-00 | [271](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=271) | Transmission control | 0 | 77 |
| 701-05 | [274](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=274) | Transmission control | 53 | 0 |
| 701-10 | [277](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=277) | Handbrake · Manual throttle | 53 | 37 |
| 702-00 | [281](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=281) | Pedals · for cars with | 95 | 27 |
| 702-05 | [286](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=286) | Pedals | 0 | 68 |
| 801-00 | [289](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=289) | Body in white | 0 | 3 |
| 801-05 | [291](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=291) | Frame · Front | 28 | 5 |
| 801-10 | [294](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=294) | Frame · Rear | 29 | 4 |
| 801-15 | [297](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=297) | Interior panelling | 41 | 10 |
| 801-20 | [301](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=301) | Exterior panelling | 44 | 4 |
| 802-00 | [304](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=304) | Bumper · Front and rear | 71 | 6 |
| 802-05 | [308](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=308) | Bumper · Front | 0 | 51 |
| 802-10 | [311](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=311) | Bumper · Rear | 0 | 33 |
| 803-00 | [314](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=314) | Lid · Front | 35 | 2 |
| 803-05 | [317](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=317) | Lid · Engine compartment | 52 | 4 |
| 803-10 | [320](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=320) | Lid · Rear | 64 | 5 |
| 804-00 | [324](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=324) | Door · with installation parts | 74 | 28 |
| 804-05 | [329](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=329) | Door · with installation parts | 14 | 0 |
| 804-10 | [331](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=331) | Door glass frame | 23 | 13 |
| 805-00 | [334](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=334) | window glazing | 31 | 7 |
| 807-00 | [337](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=337) | Interior equipment · Front | 47 | 17 |
| 807-05 | [342](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=342) | Interior equipment · Rear | 40 | 34 |
| 807-10 | [347](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=347) | Sound absorber | 28 | 4 |
| 808-00 | [350](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=350) | Seat | 60 | 45 |
| 809-00 | [358](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=358) | Dashboard · Door mirror | 50 | 16 |
| 809-05 | [361](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=361) | Interior mirror · Glove compartment | 32 | 9 |
| 810-00 | [364](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=364) | Decorative fittings | 52 | 28 |
| 811-00 | [368](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=368) | Roof | 44 | 13 |
| 812-00 | [372](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=372) | Seat belt · with | 15 | 45 |
| 813-00 | [376](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=376) | Ventilation · Heating | 51 | 9 |
| 813-05 | [379](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=379) | Ventilation · Heating | 15 | 1 |
| 898-00 | [381](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=381) | Number plate · Mount | 12 | 7 |
| 901-00 | [383](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=383) | Regulator · Generator | 37 | 18 |
| 901-05 | [386](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=386) | Electrical equipment · Engine | 71 | 29 |
| 901-10 | [391](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=391) | Engine electrics | 0 | 45 |
| 901-15 | [394](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=394) | Engine electrics | 54 | 14 |
| 902-00 | [399](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=399) | Battery · Fuse box | 26 | 11 |
| 902-05 | [402](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=402) | Generator · Single parts | 55 | 12 |
| 902-10 | [407](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=407) | Wiring harnesses | 50 | 26 |
| 902-15 | [412](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=412) | Wiring harnesses | 0 | 51 |
| 903-00 | [416](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=416) | Switch · Dashboard trim | 26 | 18 |
| 903-05 | [419](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=419) | Switch · Relay | 37 | 18 |
| 903-10 | [423](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=423) | Steering column switch | 0 | 8 |
| 903-15 | [425](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=425) | Steering column switch | 0 | 34 |
| 903-20 | [428](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=428) | Steering column switch | 21 | 0 |
| 903-25 | [430](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=430) | Steering column switch | 0 | 19 |
| 904-00 | [432](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=432) | Windscreen wiper system | 0 | 33 |
| 904-05 | [435](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=435) | Windscreen wiper system | 29 | 0 |
| 904-10 | [438](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=438) | Windscreen washer system | 0 | 12 |
| 904-15 | [440](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=440) | Windscreen washer system | 14 | 0 |
| 904-20 | [442](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=442) | Headlight washer system | 25 | 4 |
| 905-00 | [444](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=444) | Headlamp | 109 | 5 |
| 905-05 | [450](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=450) | Lights | 66 | 9 |
| 906-00 | [454](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=454) | Instruments | 22 | 15 |
| 909-00 | [457](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=457) | Catalytic converter · Counter switch | 0 | 16 |
| 998-00 | [459](../Stock%20parts/KAT570_USA_914_76_KATALOG.pdf#page=459) | Accessories · Radio | 47 | 3 |
