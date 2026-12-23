# Help verify a Porsche 914 part

Owners, restorers, machinists and CAD contributors are welcome. A photo showing a mismatch can be as useful as a complete model.

## Report a measurement or a fit problem

Select the part in the [viewer](https://tk0130.github.io/Open-914/) and use **Report fit**, or [start a new issue](https://github.com/TK0130/Open-914/issues/new). Search the existing reports first if you know the part number. You can paste this checklist into a report.

- **Part** — viewer key, BOM row, stamped or cast number, side and any supersession.
- **Vehicle** — year, market, engine, relevant options, original or replacement part and known repairs. Omit private information.
- **Model** — link to the exact CAD file and commit. In GitHub, press Y on the file page to copy a permanent revision link.
- **Setup** — identify the datums, tool, units, resolution, estimated uncertainty and whether the part was installed, loose or clamped.
- **Comparison** — record each CAD dimension beside the measured value. Give the direction and size of any discrepancy. State what fitted, what failed and what remains unchecked.
- **Evidence** — attach annotated photos with a scale in the measurement plane, a sketch, or scans with units and alignment information. Share only material you have permission to publish.

| Feature and reference points | CAD (mm) | Observed (mm) | Uncertainty (mm) | Notes |
| --- | ---: | ---: | ---: | --- |
| | | | | |

For a panel, several sections taken from a common datum are particularly helpful. For the rear fenders, record the two wheel-opening edges at a known height, the top of the opening and the distance from the trunk seam to the outer shoulder. A straightedge or contour gauge photographed square-on helps show where the curvature changes.

Start with inspection or a non-load-bearing template. Do not road-test an unverified part, place a load on it or use an estimated point to lift a vehicle. Report a negative result even if you cannot suggest a correction.

## Propose a CAD change

1. Branch from the [working CAD branch](https://github.com/TK0130/Open-914/tree/codex/1974-us-bom-chassis). Identify the affected keys and link the evidence.
2. Keep the source editable and the original units clear. Master coordinates use millimeters, X aft, Y toward the vehicle's right and Z up. Document any scan alignment or mirroring.
3. Update the relevant generator, CAD exports, evidence notes and [BOM progress](bom/progress.json). Follow the [master build instructions](cad/master/README.md) for affected assemblies. Run `python scripts/verify.py` and include matched views or sections in your pull request.
4. Request a category change only for the exact revision and features the evidence supports. Record the contributor, date, method, discrepancies and remaining limits in a repository file. Link that file from [categories.json](cad/master/categories.json) and list each affected occurrence key once. Preserve earlier evidence when the category changes. Revisit the classification when the geometry changes.

The [category definitions](README.md#how-to-read-the-cad-categories) distinguish the source of geometry from physical validation. A review needs a documented human comparison. A test needs an actual part or fit check and recorded results. An unresolved mismatch should remain visible in the record. Do not promote a whole assembly because one fastener fitted.
