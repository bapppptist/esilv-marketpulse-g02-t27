"""MarketPulse - Dashboard Dash (TD11).

Le dashboard consomme uniquement build_market_snapshot() de src/main.py :
aucun appel au provider, aucun recalcul financier.
"""

from pathlib import Path
import sys

# Rendre la racine du dépôt importable avant les imports src.*
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go


THEMES = {
    "dark": {
        "page_bg": "#0b0f19",
        "container_bg": "#111827",
        "card_bg": "#1e293b",
        "text_primary": "#f8fafc",
        "text_secondary": "#94a3b8",
        "text_muted": "#64748b",
        "border": "#334155",
        "card_border": "1px solid #334155",
        "card_shadow": "0 10px 25px -5px rgba(0, 0, 0, 0.5), 0 8px 10px -6px rgba(0, 0, 0, 0.5)",
        "plot_template": "plotly_dark",
        "chart_bg": "#1e293b",
        "btn_bg": "#1e293b",
        "btn_border": "1px solid #475569",
        "btn_color": "#f8fafc",
        "btn_text": "☀️ Light Mode",
        "badge_bg": "rgba(34, 197, 94, 0.15)",
        "badge_border": "1px solid rgba(34, 197, 94, 0.4)",
        "badge_color": "#4ade80",
    },
    "light": {
        "page_bg": "#f8fafc",
        "container_bg": "#ffffff",
        "card_bg": "#ffffff",
        "text_primary": "#0f172a",
        "text_secondary": "#64748b",
        "text_muted": "#94a3b8",
        "border": "#e2e8f0",
        "card_border": "1px solid #e2e8f0",
        "card_shadow": "0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.05)",
        "plot_template": "plotly_white",
        "chart_bg": "#ffffff",
        "btn_bg": "#f1f5f9",
        "btn_border": "1px solid #cbd5e1",
        "btn_color": "#0f172a",
        "btn_text": "🌙 Dark Mode",
        "badge_bg": "rgba(22, 163, 74, 0.1)",
        "badge_border": "1px solid rgba(22, 163, 74, 0.25)",
        "badge_color": "#16a34a",
    },
}

FONT_FAMILY = "Segoe UI, Inter, -apple-system, sans-serif"


def create_base_100_figure(snapshot, is_dark=True, show_benchmark=True):
    """Graphique comparatif base 100 (instrument et, si demandé, benchmark)."""
    inst_series = snapshot["instrument_base_100"]
    bm_series = snapshot["benchmark_base_100"]

    inst_ticker = snapshot["instrument"]["ticker"]
    inst_name = snapshot["instrument"]["name"]
    bm_ticker = snapshot["benchmark"]["ticker"]
    bm_name = snapshot["benchmark"]["name"]

    dates = [row["date"] for row in inst_series]
    inst_values = [row["value"] for row in inst_series]
    bm_values = [row["value"] for row in bm_series]

    fig = go.Figure()

    inst_color = "#38bdf8" if is_dark else "#2563eb"
    bm_color = "#f43f5e" if is_dark else "#dc2626"
    line_ref_color = "#64748b" if is_dark else "#94a3b8"

    fig.add_trace(go.Scatter(
        x=dates,
        y=inst_values,
        mode="lines+markers",
        name=f"{inst_ticker} ({inst_name})",
        line=dict(color=inst_color, width=3),
        marker=dict(size=6, color=inst_color),
    ))

    if show_benchmark:
        fig.add_trace(go.Scatter(
            x=dates,
            y=bm_values,
            mode="lines+markers",
            name=f"{bm_ticker} ({bm_name})",
            line=dict(color=bm_color, width=2, dash="dash"),
            marker=dict(size=5, color=bm_color),
        ))

    fig.add_hline(
        y=100.0,
        line_width=1,
        line_dash="dot",
        line_color=line_ref_color,
        annotation_text="Base 100 (Origin)",
        annotation_position="bottom right",
        annotation_font=dict(color=line_ref_color, size=11),
    )

    theme_cfg = THEMES["dark" if is_dark else "light"]
    bg_color = theme_cfg["chart_bg"]
    text_color = theme_cfg["text_primary"]
    grid_color = "#334155" if is_dark else "#f1f5f9"

    fig.update_layout(
        title=dict(
            text="Normalized Relative Performance (Base 100)",
            font=dict(size=18, color=text_color, family=FONT_FAMILY),
        ),
        xaxis=dict(title="Trading Date", gridcolor=grid_color, color=text_color,
                   showline=True, linecolor=grid_color),
        yaxis=dict(title="Base 100 Level", gridcolor=grid_color, color=text_color,
                   showline=True, linecolor=grid_color),
        template=theme_cfg["plot_template"],
        plot_bgcolor=bg_color,
        paper_bgcolor=bg_color,
        font=dict(color=text_color, family=FONT_FAMILY),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
                    font=dict(color=text_color)),
        margin=dict(l=40, r=40, t=60, b=40),
        hovermode="x unified",
    )

    return fig


def button_style(t):
    """Style du bouton de thème selon la palette."""
    return {
        "backgroundColor": t["btn_bg"],
        "color": t["btn_color"],
        "border": t["btn_border"],
        "padding": "10px 18px",
        "borderRadius": "8px",
        "cursor": "pointer",
        "fontWeight": "600",
        "fontSize": "14px",
        "boxShadow": "0 2px 4px rgba(0,0,0,0.1)",
        "transition": "all 0.2s ease-in-out",
    }


def controls_style(t):
    """Style de la barre de contrôles (bouton + case benchmark)."""
    return {
        "display": "flex",
        "justifyContent": "flex-end",
        "alignItems": "center",
        "gap": "20px",
        "marginBottom": "16px",
        "color": t["text_primary"],
        "fontSize": "14px",
    }


def render_header(snapshot, is_dark):
    """En-tête : titre, badge, fournisseur, période et fréquence (sans le bouton)."""
    t = THEMES["dark" if is_dark else "light"]
    return html.Div(
        style={
            "display": "flex",
            "justifyContent": "space-between",
            "alignItems": "center",
            "borderBottom": f"2px solid {t['border']}",
            "paddingBottom": "20px",
            "marginBottom": "28px",
            "flexWrap": "wrap",
            "gap": "16px",
        },
        children=[
            html.Div(
                children=[
                    html.Div(
                        style={"display": "flex", "alignItems": "center", "gap": "12px", "marginBottom": "8px"},
                        children=[
                            html.H1(
                                "MarketPulse Dashboard",
                                style={"margin": "0", "color": t["text_primary"], "fontSize": "28px", "fontWeight": "800"},
                            ),
                            html.Span(
                                "CONNECTED",
                                style={
                                    "backgroundColor": t["badge_bg"],
                                    "border": t["badge_border"],
                                    "color": t["badge_color"],
                                    "fontSize": "11px",
                                    "fontWeight": "700",
                                    "padding": "3px 8px",
                                    "borderRadius": "12px",
                                    "letterSpacing": "0.5px",
                                },
                            ),
                        ],
                    ),
                    html.Div(
                        style={"display": "flex", "gap": "20px", "color": t["text_secondary"], "fontSize": "14px", "flexWrap": "wrap"},
                        children=[
                            html.Span(f"Provider: {snapshot['provider']}"),
                            html.Span(f"Lookback: {snapshot['lookback']}"),
                            html.Span(f"Interval: {snapshot['interval']}"),
                        ],
                    ),
                ]
            ),
        ],
    )


def render_kpis(snapshot, is_dark):
    """Quatre cartes : instrument, benchmark, performance relative, période observée."""
    t = THEMES["dark" if is_dark else "light"]
    inst_return = snapshot["instrument_return"]
    bm_return = snapshot["benchmark_return"]
    rel_perf = snapshot["relative_performance"]

    # Période réellement observée : lecture du snapshot, aucun calcul financier
    series = snapshot["instrument_base_100"]
    nb_dates = len(series)
    first_date = series[0]["date"] if series else "-"
    last_date = series[-1]["date"] if series else "-"

    inst_color = "#38bdf8" if is_dark else "#2563eb"
    bm_color = "#f43f5e" if is_dark else "#dc2626"
    rel_color = "#4ade80" if rel_perf >= 0 else "#f87171"
    period_color = "#a78bfa" if is_dark else "#7c3aed"

    card_common = {
        "backgroundColor": t["card_bg"],
        "padding": "22px",
        "borderRadius": "10px",
        "boxShadow": t["card_shadow"],
        "border": t["card_border"],
        "transition": "all 0.3s ease",
    }
    label_style = {"fontSize": "12px", "color": t["text_secondary"], "fontWeight": "700", "letterSpacing": "0.5px"}
    title_style = {"margin": "8px 0 14px 0", "color": t["text_primary"], "fontSize": "18px"}
    note_style = {"fontSize": "12px", "color": t["text_muted"], "marginTop": "4px"}

    return html.Div(
        style={
            "display": "grid",
            "gridTemplateColumns": "repeat(auto-fit, minmax(240px, 1fr))",
            "gap": "22px",
            "marginBottom": "32px",
        },
        children=[
            html.Div(
                style={**card_common, "borderLeft": f"5px solid {inst_color}"},
                children=[
                    html.Div("SELECTED INSTRUMENT", style=label_style),
                    html.H3(f"{snapshot['instrument']['ticker']} - {snapshot['instrument']['name']}", style=title_style),
                    html.Div(f"{inst_return:+.2f}%", style={"fontSize": "32px", "fontWeight": "800", "color": inst_color}),
                    html.Div("Period return", style=note_style),
                ],
            ),
            html.Div(
                style={**card_common, "borderLeft": f"5px solid {bm_color}"},
                children=[
                    html.Div("BENCHMARK INDEX", style=label_style),
                    html.H3(f"{snapshot['benchmark']['ticker']} - {snapshot['benchmark']['name']}", style=title_style),
                    html.Div(f"{bm_return:+.2f}%", style={"fontSize": "32px", "fontWeight": "800", "color": bm_color}),
                    html.Div("Period return", style=note_style),
                ],
            ),
            html.Div(
                style={**card_common, "borderLeft": f"5px solid {rel_color}"},
                children=[
                    html.Div("RELATIVE PERFORMANCE", style=label_style),
                    html.H3(f"{snapshot['instrument']['ticker']} vs {snapshot['benchmark']['ticker']}", style=title_style),
                    html.Div(f"{rel_perf:+.2f} pts", style={"fontSize": "32px", "fontWeight": "800", "color": rel_color}),
                    html.Div("Arithmetic difference (percentage points)", style=note_style),
                ],
            ),
            html.Div(
                style={**card_common, "borderLeft": f"5px solid {period_color}"},
                children=[
                    html.Div("OBSERVED PERIOD", style=label_style),
                    html.H3(f"{first_date} → {last_date}", style=title_style),
                    html.Div(f"{nb_dates} dates", style={"fontSize": "32px", "fontWeight": "800", "color": period_color}),
                    html.Div("Common dates (instrument & benchmark)", style=note_style),
                ],
            ),
        ],
    )


def page_style(t):
    return {
        "fontFamily": FONT_FAMILY,
        "backgroundColor": t["page_bg"],
        "minHeight": "100vh",
        "padding": "36px 20px",
        "transition": "background-color 0.3s ease",
    }


def chart_card_style(t):
    return {
        "backgroundColor": t["card_bg"],
        "padding": "24px",
        "borderRadius": "10px",
        "boxShadow": t["card_shadow"],
        "border": t["card_border"],
        "transition": "all 0.3s ease",
    }


def create_app():
    """Construit le snapshot une seule fois, le layout et le callback."""
    from src.main import build_market_snapshot
    snapshot = build_market_snapshot()

    app = Dash(__name__, title="MarketPulse Dashboard")
    dark = THEMES["dark"]

    app.layout = html.Div(
        id="page-wrapper",
        style=page_style(dark),
        children=[
            html.Div(
                style={"maxWidth": "1200px", "margin": "0 auto"},
                children=[
                    # Contrôles hors du header recréé par le callback
                    html.Div(
                        id="controls-bar",
                        style=controls_style(dark),
                        children=[
                            dcc.Checklist(
                                id="visible-series",
                                options=[{"label": " Benchmark", "value": "benchmark"}],
                                value=["benchmark"],
                            ),
                            html.Button(
                                dark["btn_text"],
                                id="theme-toggle-btn",
                                n_clicks=1,
                                style=button_style(dark),
                            ),
                        ],
                    ),
                    html.Div(id="header-container", children=render_header(snapshot, is_dark=True)),
                    html.Div(id="kpis-container", children=render_kpis(snapshot, is_dark=True)),
                    html.Div(
                        id="chart-card",
                        style=chart_card_style(dark),
                        children=[
                            dcc.Graph(
                                id="base-100-comparison-chart",
                                figure=create_base_100_figure(snapshot, is_dark=True, show_benchmark=True),
                                config={"displayModeBar": False},
                            ),
                        ],
                    ),
                ],
            ),
        ],
    )

    @app.callback(
        Output("page-wrapper", "style"),
        Output("header-container", "children"),
        Output("kpis-container", "children"),
        Output("chart-card", "style"),
        Output("base-100-comparison-chart", "figure"),
        Output("theme-toggle-btn", "children"),
        Output("theme-toggle-btn", "style"),
        Output("controls-bar", "style"),
        Input("theme-toggle-btn", "n_clicks"),
        Input("visible-series", "value"),
        prevent_initial_call=True,
    )
    def toggle_theme(n_clicks, selected_values):
        is_dark = (n_clicks % 2 == 1)
        t = THEMES["dark" if is_dark else "light"]
        show_benchmark = "benchmark" in (selected_values or [])

        return (
            page_style(t),
            render_header(snapshot, is_dark),
            render_kpis(snapshot, is_dark),
            chart_card_style(t),
            create_base_100_figure(snapshot, is_dark=is_dark, show_benchmark=show_benchmark),
            t["btn_text"],
            button_style(t),
            controls_style(t),
        )

    return app


def main():
    app = create_app()
    print("MarketPulse Dashboard ready on http://127.0.0.1:8050")
    app.run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()