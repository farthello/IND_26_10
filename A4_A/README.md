# A4 - IFC daylight screening

**Course:** DTU 41934 Advanced BIM  
**Group:** 10  
**Focus area:** Indoor - windows and natural light

## Summary

The tool in [A4](../A4) uses Python and IfcOpenShell to compare window area with room floor area in an IFC model. It identifies spaces and windows, matches windows to rooms using geometry, and exports a room table with screening statuses and summary counts.

This README is stored in `A4_A`, but describes the code and outputs in `A4`. The tool implements a preliminary 10% window-to-floor-area check. It does not verify full daylight compliance.

## Purpose and use case

The analysis supports daylight design review by highlighting rooms with low window-to-floor-area ratios and cases that need further investigation. Room and window GlobalIds allow the findings to be traced back to the source model.

The workflow develops the daylight idea described in [A2](../A2/README.md), using the IFC extraction concepts introduced in [A3](../A3/README.md). The current code provides extraction, screening and JSON reporting. Glazing-deficit calculations, window-size scenarios and automatic model changes are not implemented.

## Method

The runner opens the IFC model once and passes it to the daylight analysis without modifying it. For each run, the tool:

1. Retrieves `IfcSpace`, `IfcWindow` and building-storey information.
2. Reads the model's area and length units for conversion to square metres.
3. Creates bounding boxes and estimates storey assignments from elevations.
4. Matches windows to spaces using geometry and storey information.
5. Extracts floor and window areas, and classifies room use from name keywords.
6. Calculates room ratios, assigns screening statuses and writes JSON results.

The screening calculation is:

```text
Window-to-floor ratio (%) = 100 × assigned window area / room floor area
```

For example, a relevant room with a floor area of 30 m² and 2.4 m² of assigned window area has an 8% ratio and receives `FAIL`, provided its required area data is available. This is an illustrative calculation, not a result from the model.

## Advanced Building Design

### Relevant stages

The tool is primarily useful in stages B and C, with a supporting role in stage D.

| Stage | Application of the tool |
| --- | --- |
| A – Analyse needs and develop strategies | Can support an initial assessment of an existing benchmark model, provided spaces, windows and area information are available. |
| B – Design and analyse options | Screens separately exported design alternatives to compare window-to-floor-area ratios and identify rooms requiring changes or further investigation. |
| C – Integrate building systems | Supports coordination between architectural and indoor-environment design by repeating the screening after changes to room layouts or windows. |
| D – Detail and communicate the final design | Provides a traceable room table and summary counts for reporting the final screening results, including unresolved issues and limitations. |

Comparisons between alternatives require separate runs and interpretation of the exported results. The tool does not automatically generate or modify design alternatives.

### Relevant subjects

Architectural design teams can use the results to review room layouts and window provision. Indoor-environment and daylight specialists can use the screening to identify rooms requiring detailed daylight assessment. BIM and PM/ICT teams can use the GlobalIds and review statuses to coordinate model checks and communicate findings.

### Required model information

The model must contain `IfcSpace` and `IfcWindow` entities, usable geometry and placement information for matching windows to rooms, floor-area quantities, and window areas or overall dimensions. Model units and storey information support area conversion and spatial matching. Descriptive room names are needed for the current keyword-based room-use classification.

The detailed sources and fallback methods are listed under “IFC information used”.

## IFC information used

| Information | Source and use |
| --- | --- |
| Rooms | `IfcSpace`, with `Name`, `LongName` and `GlobalId` for identification and room-use classification. |
| Floor area | The first recognised area quantity found, including `NetFloorArea`, `GrossFloorArea`, `Area`, `NetArea`, `GrossArea` or `FloorArea`. |
| Windows | `IfcWindow`, with geometry and identifiers for room matching. |
| Window area | An area quantity, then an area-named property, then `OverallWidth × OverallHeight` as a fallback. |
| Storeys | `IfcBuildingStorey` elevations and spatial relationships. |
| Units | Model area units for stored areas and squared length units for width-by-height calculations. |

## Run the tool

Use a Python environment with `ifcopenshell` and `numpy` installed. From the repository root:

```powershell
python -m pip install ifcopenshell numpy
python A4/runall.py
```

The default model is `../model/25-08-D-ARCH.ifc`, configured in [A4/settings.py](../A4/settings.py) and resolved relative to `A4`. To select another model:

```powershell
python A4/runall.py "model/B308X.ifc"
```

Command-line model paths are relative to the terminal's working directory. To choose a separate output folder:

```powershell
python A4/runall.py "model/B308X.ifc" --results-dir "outputs/a4"
```

## Code structure

| File or folder in `A4` | Responsibility |
| --- | --- |
| [runall.py](../A4/runall.py) | Opens the model, runs registered analyses and saves results. |
| [settings.py](../A4/settings.py) | Defines the default IFC path. |
| [daylight/src/main.py](../A4/daylight/src/main.py) | Provides the reusable `analyse(model)` entry point. |
| [daylight/src/analysis_formatted.py](../A4/daylight/src/analysis_formatted.py) | Builds the room table and screening-status counts. |
| [analyse_model/src/analyse_model.py](../A4/analyse_model/src/analyse_model.py) | Coordinates geometry matching, area extraction and room data. |
| Individual function folders | Separate the 13 analysis functions, including area extraction, bounding-box checks and window matching. |
| [common](../A4/common) | Holds room-use keywords, the function registry and call-recording support. |
| [function_outputs.py](../A4/function_outputs.py) | Collects function-call records and writes individual JSON files. |
| [tests](../A4/tests) | Contains automated checks for the runner and analysis. |

With `A4` on the Python import path, `from daylight.src.main import analyse` provides access to the analysis for an already-open IFC model. Calling `analyse(model)` returns JSON-compatible data without writing files. The runner adds call recording and file output.

## Outputs and interpretation

A normal run creates a combined result at:

```text
A4/results/run-<UTC-time>-<unique-suffix>/result.json
```

This contains the room table, detailed room/window data, summary counts, threshold, limitations, run ID and records for all 13 functions. Room rows include storey, name, use, floor area, assigned window area, window count, ratio and screening status.

| Status | Meaning |
| --- | --- |
| `OK` | A room recognised as relevant has usable area data and a ratio of at least 10%. |
| `FAIL` | A room recognised as relevant has usable area data and a ratio below 10%. |
| `REVIEW USE` | The room name does not identify a recognised relevant or excluded use. |
| `MISSING AREA` | A relevant room has no usable floor-area ratio or an assigned window has no area. |
| `N/A` | The room name matches an excluded-use keyword. |

Each function also receives `A4/<function>/results/result_<function>.json`, recording its inputs, outputs and call count. Repeated calls are retained. A function that was not used is marked `not_called`; for example, the runner calls `analyse_model` directly rather than the path-based `run_ifc_analysis` wrapper.

Individual function files are replaced on subsequent successful runs, while combined run folders preserve earlier results. With `--results-dir`, the combined file is placed under `<folder>/daylight/run-.../` and individual files under `<folder>/<function>/results/`. Matching run IDs help identify records from the same execution. A failed write can leave partial output.

## Limitations

Window quantities and overall dimensions may include frames; the tool does not establish corrected glass area or apply transmittance and shading corrections. The first recognised floor-area quantity is used without enforcing a consistent net or gross area definition.

Window matching relies on bounding boxes and heuristic storey-elevation scaling. Missing geometry or unassigned windows can produce a zero window area and a misleading `FAIL`. Room-use classification depends on English name keywords and requires review. An `OK` status therefore means only that the implemented screening threshold was reached.

Review quantities, window associations, room uses and model coverage before drawing design conclusions. Record the model version and code revision when sharing results.

## Validation

Run the existing automated checks from the repository root:

```powershell
python -B -m unittest discover -s A4/tests
```

The tests cover module structure, repeated function-call recording, JSON serialization, command-line execution, preservation of model inputs and previous results, and screening statuses. These checks verify software behaviour; representative room quantities and window assignments still need comparison with the source model.

