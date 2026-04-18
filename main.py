from __future__ import annotations

from pathlib import Path

try:
    from .automation import run_pipeline
except ImportError:
    from automation import run_pipeline


BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

REPORT_PATH = REPORTS_DIR / "bus_report.xlsx"


if __name__ == "__main__":
    try:
        result = run_pipeline(
            origin="Bursa",
            destination="Aydın",
            departure_date="2026-05-03",
            report_path=REPORT_PATH,
        )
        print("Pipeline tamamlandi")
        print(result["summary"])
        print(f"Excel rapor: {result['excel_path']}")
        print(f"CSV rapor: {result['csv_path']}")
    except Exception as exc:
        print(f"Hata oluştu: {exc}")
