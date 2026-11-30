"""Build readable room rows and summary counts without changing analysis data."""

from common._recording import recorded
from common.constants import EXCLUDED_TYPES


@recorded
def format_results(results, threshold=10.0):
    """Return JSON-compatible presentation data for window-area screening."""
    rows = []
    for room in results["rooms"]:
        area = room["floor_area"]
        window_area = room["total_window_area"]
        ratio = 100 * window_area / area if area and area > 0 else None
        use = (room["long_name"] or room["name"]).lower()
        if any(keyword in use for keyword in EXCLUDED_TYPES):
            status = "N/A"
        elif not room["is_relevant"]:
            status = "REVIEW USE"
        elif ratio is None or any(w["area"] is None for w in room["windows"]):
            status = "MISSING AREA"
        else:
            status = "OK" if ratio >= threshold else "FAIL"
        rows.append({
            "Room GlobalId": room["global_id"],
            "Storey": room["storey"],
            "Room": room["name"],
            "Use": room["long_name"],
            "Floor area (m²)": area,
            "Window area (m²)": window_area,
            "Windows": len(room["windows"]),
            "Window-to-floor ratio (%)": ratio,
            "Screening status": status,
        })
    return {
        "title": "IFC window-to-floor-area screening",
        "assessment": "Preliminary screening, not daylight compliance verification",
        "threshold_percent": threshold,
        "rooms": rows,
        "summary": {
            "Total rooms": results["total_rooms"],
            "Rooms with windows": results["rooms_with_windows"],
            "Total windows": results["total_windows"],
            "Assigned windows": results["windows_assigned"],
            "Unassigned windows": results["total_windows"] - results["windows_assigned"],
            "Total floor area (m²)": results["total_floor_area"],
            "Assigned window area (m²)": results["total_window_area"],
            "Overall window-to-floor ratio (%)": results["overall_ratio"],
            "Status counts": {
                status: sum(row["Screening status"] == status for row in rows)
                for status in ("OK", "FAIL", "REVIEW USE", "MISSING AREA", "N/A")
            },
        },
        "limitations": [
            "Window areas may include frames and are not verified corrected glass areas.",
            "Window assignments use bounding boxes and heuristic storey elevations.",
            "Missing geometry or unassigned windows may cause misleading zero areas and FAIL statuses.",
            "Room use is classified from name keywords and requires review.",
        ],
    }
