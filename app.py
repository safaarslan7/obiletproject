from datetime import date
from pathlib import Path

import streamlit as st

try:
    from .automation import run_pipeline
    from .excel_report import format_journeys
except ImportError:
    from automation import run_pipeline
    from excel_report import format_journeys


BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)
PIPELINE_CACHE_VERSION = "v2"


st.set_page_config(
    page_title="Obilet Otobüs Analiz Paneli",
    page_icon="🚌",
    layout="wide",
)


def set_background() -> None:
    st.markdown(
        """
        <style>
        .stApp {{
            background: linear-gradient(180deg, #0b1f3a 0%, #102a43 100%);
            color: #ffffff;
        }}

        [data-testid="stAppViewContainer"]::before {{
            content: "";
            position: fixed;
            inset: 0;
            background: rgba(5, 15, 30, 0.25);
            z-index: 0;
        }}

        [data-testid="stAppViewContainer"] > .main {{
            position: relative;
            z-index: 1;
        }}

        .stApp,
        .stApp label,
        .stApp p,
        .stApp h1,
        .stApp h2,
        .stApp h3,
        .stApp div,
        .stApp span {{
            color: #ffffff;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False, ttl=300)
def run_cached_pipeline(origin: str, destination: str, departure_date: str, cache_version: str) -> dict:
    report_path = REPORTS_DIR / "bus_report.xlsx"
    return run_pipeline(origin, destination, departure_date, report_path=report_path)


set_background()

st.title("Obilet Otobüs Analiz Paneli")

with st.form("search_form"):
    col1, col2, col3, col4 = st.columns([1.2, 1.2, 1, 0.8])
    with col1:
        origin = st.text_input("Nereden", value="Bursa")
    with col2:
        destination = st.text_input("Nereye", value="Aydın")
    with col3:
        travel_date = st.date_input("Tarih", value=date.today())
    with col4:
        limit = st.number_input("Sonuç Limiti", min_value=1, max_value=100, value=10, step=1)
    submitted = st.form_submit_button("Ara", use_container_width=True)

if submitted:
    try:
        with st.spinner("Seferler hazırlanıyor..."):
            result = run_cached_pipeline(
                origin.strip(),
                destination.strip(),
                travel_date.strftime("%Y-%m-%d"),
                PIPELINE_CACHE_VERSION,
            )

        summary = result["summary"]
        frame = result["dataframe"]

        st.success(f"{summary['total_journeys']} sefer bulundu.")

        info1, info2, info3 = st.columns(3)
        info1.metric("Kalkış", f"{result['origin']['name']} ({result['origin']['id']})")
        info2.metric("Varış", f"{result['destination']['name']} ({result['destination']['id']})")
        info3.metric("Toplam Sefer", summary["total_journeys"])

        st.subheader("Özet")
        sum1, sum2, sum3 = st.columns(3)
        sum1.metric("En Düşük Fiyat", f"{summary['min_price']:.2f}" if summary["min_price"] is not None else "-")
        sum2.metric("En Yüksek Fiyat", f"{summary['max_price']:.2f}" if summary["max_price"] is not None else "-")
        sum3.metric("Ortalama Fiyat", f"{summary['avg_price']:.2f}" if summary["avg_price"] is not None else "-")

        st.subheader("Seferler")
        st.dataframe(format_journeys(frame.head(int(limit))), use_container_width=True, hide_index=True)

        st.subheader("Grafikler")
        figures = result["figures"]
        if "cheapest_journeys" in figures:
            st.pyplot(figures["cheapest_journeys"])
        if "average_price_by_company" in figures:
            st.pyplot(figures["average_price_by_company"])
        if "fastest_companies" in figures:
            st.pyplot(figures["fastest_companies"])

        excel_path = result["excel_path"]
        with open(excel_path, "rb") as file:
            st.download_button(
                "Seferleri Excel Olarak İndir",
                data=file.read(),
                file_name=excel_path.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
    except Exception as exc:
        st.error(f"Bir hata oluştu: {exc}")
