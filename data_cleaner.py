from pathlib import Path

import pandas as pd

try:
    from .excel_report import format_journeys
except ImportError:
    from excel_report import format_journeys


def clean_data(journeys):
    rows = []
    for item in journeys:
        journey = item.get("journey", {})
        rows.append(
            {
                "company": item.get("partner-name"),
                "origin": journey.get("origin"),
                "destination": journey.get("destination"),
                "departure_time": journey.get("departure"),
                "arrival_time": journey.get("arrival"),
                "price": journey.get("internet-price"),
                "currency": journey.get("currency"),
            }
        )

    frame = pd.DataFrame(rows)
    if frame.empty:
        return frame

    frame["departure_time"] = pd.to_datetime(frame["departure_time"], errors="coerce")
    frame["arrival_time"] = pd.to_datetime(frame["arrival_time"], errors="coerce")
    frame["price"] = pd.to_numeric(frame["price"], errors="coerce")
    frame["duration_minutes"] = (
        frame["arrival_time"] - frame["departure_time"]
    ).dt.total_seconds() / 60
    return frame.sort_values(["price", "departure_time"], na_position="last").reset_index(drop=True)


def export_csv(frame, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    format_journeys(frame).to_csv(path, index=False)
    return path
