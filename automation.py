from pathlib import Path

try:
    from .analyzer import create_summary
    from .data_cleaner import clean_data, export_csv
    from .data_collector import collect_data
    from .excel_report import create_excel_report
    from .visualizer import create_figures
except ImportError:
    from analyzer import create_summary
    from data_cleaner import clean_data, export_csv
    from data_collector import collect_data
    from excel_report import create_excel_report
    from visualizer import create_figures


def run_pipeline(origin, destination, departure_date, report_path="bus_report.xlsx"):
    report_path = Path(report_path)
    raw_result = collect_data(origin, destination, departure_date)
    df = clean_data(raw_result["journeys"])
    summary = create_summary(df)
    figures = create_figures(df)
    excel_path = create_excel_report(df, summary, report_path)
    csv_path = export_csv(df, report_path.with_suffix(".csv"))

    return {
        "origin": raw_result["origin"],
        "destination": raw_result["destination"],
        "dataframe": df,
        "summary": summary,
        "figures": figures,
        "excel_path": Path(excel_path),
        "csv_path": Path(csv_path),
    }


if __name__ == "__main__":
    result = run_pipeline("Bursa", "Aydın", "2026-05-03")
    print("Pipeline tamamlandi")
    print(result["summary"])
    print(f"Excel: {result['excel_path']}")
