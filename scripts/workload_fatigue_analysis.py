"""
EP-TSP — Wheeler Workload & Fatigue Study (Phase 2)
Emerson Performance (EP)

Extiende wheeler-dri-case-study de "qué pasó" (consistencia de release,
velocidad) hacia "qué podría implicar" — un proxy de carga articular de
codo basado en literatura, y una búsqueda de firma de fatiga dentro de
cada temporada.

IMPORTANTE: el proxy de torque NO es una medición biomecánica directa
(requeriría motion capture / force plate). Es una estimación basada en la
relación documentada en literatura (Driveline 2026: +4.23 Nm de torque en
varo por cada 10° de aumento de arm angle) aplicada a los datos reales de
arm angle de Wheeler. Se declara explícitamente como proxy, no medición.

Uso:
    python scripts/workload_fatigue_analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from ep_chart_style import *

DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR = Path(__file__).parent.parent / "outputs"

# Fuente: Driveline Baseball (2026) — torque en varo de codo aumenta
# ~4.23 Nm por cada 10° de aumento en arm angle (relación lineal simple,
# ver README para cita completa y limitaciones de esta estimación).
TORQUE_NM_PER_10DEG = 4.23


def load_data():
    df = pd.read_csv(DATA_DIR / "wheeler_release_data.csv")
    df["game_date"] = pd.to_datetime(df["game_date"])
    df["season"] = df["game_date"].dt.year
    df["month"] = df["game_date"].dt.month
    return df


def compute_torque_proxy(df: pd.DataFrame) -> pd.DataFrame:
    """Proxy relativo de torque: variación en Nm estimada vs. el arm angle
    más alto observado (2020), usado como línea base de referencia."""
    baseline_angle = df[df["season"] == 2020]["arm_angle"].mean()
    df = df.copy()
    df["torque_proxy_delta_nm"] = ((df["arm_angle"] - baseline_angle) / 10) * TORQUE_NM_PER_10DEG
    return df


def season_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = df.groupby("season").agg(
        n_pitches=("release_speed", "size"),
        arm_angle_mean=("arm_angle", "mean"),
        velocity_mean=("release_speed", "mean"),
        torque_proxy_mean=("torque_proxy_delta_nm", "mean"),
    ).reset_index()
    return summary


def plot_torque_proxy(summary: pd.DataFrame, lang: str) -> None:
    fig, ax1 = plt.subplots(figsize=(10, 7))
    apply_ep_style(fig, ax1)

    ax1.bar(summary["season"], summary["n_pitches"], color=EP_COLORS["grid"], alpha=0.6,
            width=0.6, zorder=2, label="Pitch volume")

    ax2 = ax1.twinx()
    ax2.plot(summary["season"], summary["torque_proxy_mean"], marker="o", markersize=9,
              color=EP_COLORS["red"], linewidth=2.5, zorder=5)
    ax2.axhline(0, color=EP_COLORS["navy"], linewidth=1, alpha=0.4, zorder=3)

    if lang == "en":
        style_axis_label(ax1, "y", "PITCH VOLUME (season)")
        ax2.set_ylabel("EST. ELBOW VARUS TORQUE CHANGE (Nm, vs. 2020 baseline)",
                        fontsize=12, color=EP_COLORS["red"],
                        fontproperties=FONT_LABEL if FONT_LABEL else None)
        style_axis_label(ax1, "x", "SEASON")
        add_finding_title(fig, ax1, "Wheeler's Redesign Lowered Estimated Elbow Load, Not Just Arm Angle",
            "Literature-based torque proxy (Driveline 2026: +4.23 Nm per 10° of arm angle) — a proxy, not a direct measurement")
        add_source(fig, "Source: Statcast pitch-level data + Driveline Baseball (2026) literature-based proxy")
        fname = OUTPUT_DIR / "torque_proxy_trend_EN.png"
    else:
        style_axis_label(ax1, "y", "VOLUMEN DE PITCHEOS (temporada)")
        ax2.set_ylabel("CAMBIO EN TORQUE EN VARO ESTIMADO (Nm, vs. línea base 2020)",
                        fontsize=12, color=EP_COLORS["red"],
                        fontproperties=FONT_LABEL if FONT_LABEL else None)
        style_axis_label(ax1, "x", "TEMPORADA")
        add_finding_title(fig, ax1, "El Rediseño de Wheeler Bajó la Carga Estimada de Codo, No Solo el Arm Angle",
            "Proxy de torque basado en literatura (Driveline 2026: +4.23 Nm por cada 10° de arm angle) — un proxy, no una medición directa")
        add_source(fig, "Fuente: Datos pitch-level de Statcast + proxy basado en literatura de Driveline Baseball (2026)")
        fname = OUTPUT_DIR / "torque_proxy_trend_ES.png"

    ax2.tick_params(axis="y", colors=EP_COLORS["red"])
    if FONT_TICK:
        for label in ax2.get_yticklabels():
            label.set_fontproperties(FONT_TICK)

    fig.tight_layout(rect=[0, 0.01, 1, 1])
    plt.savefig(fname, dpi=200, facecolor=EP_COLORS["off_white"])
    plt.close(fig)
    print(f"Guardado: {fname}")


def plot_within_season_fatigue(df: pd.DataFrame, lang: str) -> None:
    """Firma de fatiga: velocidad promedio por mes, dentro de cada temporada,
    normalizada como delta vs. el promedio de esa temporada, para ver si hay
    un patrón consistente de caída en meses tardíos."""
    monthly = df.groupby(["season", "month"]).agg(
        velocity_mean=("release_speed", "mean"),
        n=("release_speed", "size"),
    ).reset_index()
    monthly = monthly[monthly["n"] >= 20]  # evitar meses con muy pocos pitches

    season_avg = df.groupby("season")["release_speed"].transform("mean")
    df = df.copy()
    df["velocity_delta_vs_season_avg"] = df["release_speed"] - season_avg
    monthly_delta = df.groupby(["season", "month"]).agg(
        velocity_delta=("velocity_delta_vs_season_avg", "mean"),
        n=("release_speed", "size"),
    ).reset_index()
    monthly_delta = monthly_delta[monthly_delta["n"] >= 20]

    fig, ax = plt.subplots(figsize=(11, 7))
    apply_ep_style(fig, ax)

    colors_cycle = [EP_COLORS["navy"], EP_COLORS["gold"], EP_COLORS["red"],
                     EP_COLORS["green"], "#8B6BAE", "#555555", "#B0813E"]
    for i, season in enumerate(sorted(monthly_delta["season"].unique())):
        sub = monthly_delta[monthly_delta["season"] == season]
        ax.plot(sub["month"], sub["velocity_delta"], marker="o", markersize=6,
                 color=colors_cycle[i % len(colors_cycle)], linewidth=1.8,
                 alpha=0.85, label=str(season), zorder=3)

    ax.axhline(0, color=EP_COLORS["navy"], linewidth=1.2, alpha=0.5, zorder=2)

    if lang == "en":
        style_axis_label(ax, "x", "MONTH")
        style_axis_label(ax, "y", "VELOCITY CHANGE VS. OWN-SEASON AVERAGE (mph)")
        add_finding_title(fig, ax, "No Consistent Late-Season Fatigue Signature Across Six Years",
            "Monthly velocity relative to each season's own average — no repeating late-season decline pattern")
        add_source(fig, "Source: Statcast pitch-level data, 2020-2026")
        fname = OUTPUT_DIR / "within_season_fatigue_EN.png"
    else:
        style_axis_label(ax, "x", "MES")
        style_axis_label(ax, "y", "CAMBIO DE VELOCIDAD VS. PROMEDIO DE ESA TEMPORADA (mph)")
        add_finding_title(fig, ax, "Sin Firma Consistente de Fatiga Tardía en Seis Años",
            "Velocidad mensual relativa al promedio de cada temporada — sin patrón repetido de caída tardía")
        add_source(fig, "Fuente: Datos pitch-level de Statcast, 2020-2026")
        fname = OUTPUT_DIR / "within_season_fatigue_ES.png"

    legend = ax.legend(loc="lower left", ncol=4, fontsize=9.5)
    if FONT_TICK:
        for text in legend.get_texts():
            text.set_fontproperties(FONT_TICK)

    fig.tight_layout(rect=[0, 0.01, 1, 1])
    plt.savefig(fname, dpi=200, facecolor=EP_COLORS["off_white"])
    plt.close(fig)
    print(f"Guardado: {fname}")


if __name__ == "__main__":
    df = load_data()
    df = compute_torque_proxy(df)
    summary = season_summary(df)

    print("=== Resumen por temporada ===")
    print(summary.to_string(index=False))

    OUTPUT_DIR.mkdir(exist_ok=True)
    for lang in ["en", "es"]:
        plot_torque_proxy(summary, lang)
        plot_within_season_fatigue(df, lang)

    summary.to_csv(OUTPUT_DIR / "season_summary_torque_proxy.csv", index=False)
