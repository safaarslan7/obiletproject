from pathlib import Path

import pandas as pd


DISPLAY_COLUMNS = {
    "company": "Firma",
    "origin": "Kalkış",
    "destination": "Varış",
    "departure_time": "Kalkış Saati",
    "arrival_time": "Varış Saati",
    "duration_text": "Varış Süresi",
    "price": "Fiyat",
    "currency": "Para Birimi",
}


def format_journeys(frame):
    if frame.empty:
        return frame.rename(columns=DISPLAY_COLUMNS)

    formatted = frame.copy()
    for column in ["departure_time", "arrival_time"]:
        formatted[column] = formatted[column].dt.strftime("%d.%m.%Y %H:%M")
        formatted[column] = formatted[column].fillna("-")

    if "duration_minutes" in formatted:
        formatted["duration_text"] = formatted["duration_minutes"].map(
            lambda value: f"{int(value // 60)} sa {int(value % 60)} dk" if pd.notna(value) else "-"
        )

    if "price" in formatted:
        formatted["price"] = formatted["price"].map(lambda value: round(value, 2) if pd.notna(value) else None)

    if "duration_minutes" in formatted:
        formatted = formatted.drop(columns=["duration_minutes"])

    return formatted.rename(columns=DISPLAY_COLUMNS)


def create_excel_report(df, summary, report_path):
    report_path = Path(report_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    journeys_df = format_journeys(df)
    summary_df = pd.DataFrame([summary])

    with pd.ExcelWriter(report_path) as writer:
        journeys_df.to_excel(writer, sheet_name="Seferler", index=False)
        summary_df.to_excel(writer, sheet_name="Özet", index=False)

    return report_path
