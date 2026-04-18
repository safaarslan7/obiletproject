import matplotlib.pyplot as plt
import pandas as pd


def create_cheapest_journeys_figure(frame):
    if frame.empty:
        return None

    cheapest = frame.nsmallest(10, "price").copy()
    cheapest["label"] = cheapest.apply(
        lambda row: f"{row['company']} - {row['departure_time'].strftime('%H:%M') if pd.notna(row['departure_time']) else '-'}",
        axis=1,
    )

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh(cheapest["label"], cheapest["price"], color="#d23b38")
    ax.set_title("En Ucuz 10 Sefer")
    ax.set_xlabel("Fiyat")
    ax.set_ylabel("Sefer")
    ax.invert_yaxis()
    fig.tight_layout()
    return fig


def create_average_price_by_company_figure(frame):
    if frame.empty:
        return None

    average_prices = frame.groupby("company", dropna=True)["price"].mean().sort_values()

    fig, ax = plt.subplots(figsize=(10, 5))
    average_prices.plot(kind="bar", ax=ax, color="#1f6feb")
    ax.set_title("Firma Bazlı Ortalama Fiyat")
    ax.set_xlabel("Firma")
    ax.set_ylabel("Ortalama Fiyat")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    return fig


def create_fastest_companies_figure(frame):
    if frame.empty or "duration_minutes" not in frame:
        return None

    durations = frame.dropna(subset=["duration_minutes"])
    if durations.empty:
        return None

    shortest_durations = durations.groupby("company", dropna=True)["duration_minutes"].mean().sort_values().head(10)
    shortest_hours = shortest_durations / 60

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(shortest_hours.index, shortest_hours.values, color="#2d6a4f", s=100)
    ax.set_title("En Kısa Sürede Varan Firmalar")
    ax.set_xlabel("Firma")
    ax.set_ylabel("Ortalama Süre (Saat)")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return fig


def create_figures(frame):
    figures = {}

    cheapest_figure = create_cheapest_journeys_figure(frame)
    average_price_figure = create_average_price_by_company_figure(frame)
    fastest_companies_figure = create_fastest_companies_figure(frame)

    if cheapest_figure is not None:
        figures["cheapest_journeys"] = cheapest_figure
    if average_price_figure is not None:
        figures["average_price_by_company"] = average_price_figure
    if fastest_companies_figure is not None:
        figures["fastest_companies"] = fastest_companies_figure

    return figures
