import dash
from dash import dcc, html, Input, Output, State
import plotly.graph_objects as go
import pandas as pd
import os

# ── Load all data ──────────────────────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

COMPANIES = ["Amazon", "Apple", "Facebook", "Google", "Microsoft",
             "Netflix", "Tesla", "Uber", "Walmart", "Zoom"]

COLORS = {
    "Amazon":    "#E8771A",
    "Apple":     "#6E6E73",
    "Facebook":  "#1877F2",
    "Google":    "#34A853",
    "Microsoft": "#00A4EF",
    "Netflix":   "#E50914",
    "Tesla":     "#CC0000",
    "Uber":      "#2D2D2D",
    "Walmart":   "#0071CE",
    "Zoom":      "#2D8CFF",
}

dfs = {}
for company in COMPANIES:
    path = os.path.join(DATA_DIR, f"{company}.csv")
    if os.path.exists(path):
        df = pd.read_csv(path, parse_dates=["Date"])
        df["Company"] = company
        df = df.sort_values("Date").reset_index(drop=True)
        dfs[company] = df

all_df = pd.concat(dfs.values(), ignore_index=True)

app = dash.Dash(__name__)
server = app.server
app.title = "Tech Stock Dashboard"

CHART_BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#F8F9FB",
    font=dict(family="Inter, sans-serif", color="#444", size=11),
    margin=dict(l=10, r=10, t=10, b=10),
    legend=dict(
        bgcolor="rgba(255,255,255,0.8)",
        bordercolor="#E0E0E0",
        borderwidth=1,
        font=dict(size=10, color="#555"),
        orientation="h",
        y=-0.25,
        x=0,
    ),
    xaxis=dict(gridcolor="#EBEBEB", linecolor="#D0D0D0", tickcolor="#CCC", zeroline=False),
    yaxis=dict(gridcolor="#EBEBEB", linecolor="#D0D0D0", tickcolor="#CCC", zeroline=False),
    hovermode="x unified",
)

def card(number, title, insight, graph_id):
    return html.Div(
        style={
            "backgroundColor": "#FFFFFF",
            "border": "1px solid #E8EAF0",
            "borderRadius": "10px",
            "padding": "20px 22px",
            "boxShadow": "0 1px 4px rgba(0,0,0,0.06)",
        },
        children=[
            html.Div(
                style={"display": "flex", "alignItems": "center", "gap": "10px", "marginBottom": "4px"},
                children=[
                    html.Span(f"{number:02d}", style={"fontSize": "10px", "color": "#AAB",
                                                       "fontWeight": "600", "letterSpacing": "1px"}),
                    html.Span(title, style={"fontSize": "11px", "fontWeight": "700",
                                            "color": "#333", "textTransform": "uppercase"}),
                ],
            ),
            html.P(insight, style={"fontSize": "11px", "color": "#888",
                                   "margin": "0 0 12px", "lineHeight": "1.5"}),
            dcc.Graph(id=graph_id, config={"displayModeBar": False}, style={"height": "260px"}),
        ],
    )

app.layout = html.Div(
    style={"backgroundColor": "#F0F2F7", "minHeight": "100vh", "fontFamily": "Inter, sans-serif"},
    children=[
        # Header
        html.Div(
            style={
                "background": "linear-gradient(135deg, #1a1f36 0%, #2d3561 100%)",
                "padding": "22px 44px",
                "display": "flex", "alignItems": "center", "gap": "16px",
            },
            children=[
                html.Div([
                    html.H1("Tech Stock Dashboard",
                            style={"margin": 0, "fontSize": "22px", "fontWeight": "700",
                                   "color": "#FFF", "letterSpacing": "0.3px"}),
                    html.P("FAANG + Microsoft · Tesla · Uber · Walmart · Zoom  ·  2015–2021",
                           style={"margin": "4px 0 0", "fontSize": "11px",
                                  "color": "rgba(255,255,255,0.45)"}),
                ]),
                html.Div(
                    style={"marginLeft": "auto", "backgroundColor": "rgba(255,255,255,0.08)",
                           "borderRadius": "10px", "padding": "12px 20px",
                           "border": "1px solid rgba(255,255,255,0.15)", "minWidth": "280px"},
                    children=[
                        html.P("HOW TO USE",
                               style={"margin": "0 0 8px", "fontSize": "9px", "fontWeight": "700",
                                      "letterSpacing": "2px", "color": "rgba(255,255,255,0.4)"}),
                        html.Div([
                            html.Div([
                                html.Span("🖱 Drag", style={"fontWeight": "700", "color": "#FFF",
                                                             "fontSize": "11px", "marginRight": "6px"}),
                                html.Span("on Chart 01 to select a time range",
                                          style={"fontSize": "11px", "color": "rgba(255,255,255,0.6)"}),
                            ], style={"marginBottom": "5px"}),
                            html.Div([
                                html.Span("↩ Double-click", style={"fontWeight": "700", "color": "#FFF",
                                                                     "fontSize": "11px", "marginRight": "6px"}),
                                html.Span("on Chart 01 to reset all charts",
                                          style={"fontSize": "11px", "color": "rgba(255,255,255,0.6)"}),
                            ], style={"marginBottom": "5px"}),
                            html.Div([
                                html.Span("☑ Checkboxes", style={"fontWeight": "700", "color": "#FFF",
                                                                   "fontSize": "11px", "marginRight": "6px"}),
                                html.Span("to show/hide companies",
                                          style={"fontSize": "11px", "color": "rgba(255,255,255,0.6)"}),
                            ], style={"marginBottom": "5px"}),
                            html.Div([
                                html.Span("🔍 Hover", style={"fontWeight": "700", "color": "#FFF",
                                                              "fontSize": "11px", "marginRight": "6px"}),
                                html.Span("over any chart for exact values",
                                          style={"fontSize": "11px", "color": "rgba(255,255,255,0.6)"}),
                            ]),
                        ]),
                    ],
                ),
            ],
        ),

        # Controls
        html.Div(
            style={"backgroundColor": "#FFF", "borderBottom": "1px solid #E8EAF0",
                   "padding": "14px 44px", "boxShadow": "0 1px 3px rgba(0,0,0,0.05)"},
            children=[
                html.Label("COMPANIES", style={"fontSize": "9px", "fontWeight": "700",
                                                "letterSpacing": "2px", "color": "#AAB",
                                                "display": "block", "marginBottom": "8px"}),
                dcc.Checklist(
                    id="company-filter",
                    options=[{"label": f"  {c}", "value": c} for c in COMPANIES],
                    value=["Amazon", "Apple", "Google", "Microsoft", "Netflix", "Tesla"],
                    inline=True,
                    style={"fontSize": "12px", "color": "#444"},
                    inputStyle={"marginRight": "4px", "accentColor": "#2d3561"},
                    labelStyle={"marginRight": "16px"},
                ),
            ],
        ),

        dcc.Store(id="brush-range"),

        # Charts
        html.Div(
            style={"padding": "22px 44px", "display": "grid",
                   "gridTemplateColumns": "1fr 1fr", "gap": "16px"},
            children=[
                # Chart 1 - full width, brushing source
                html.Div(
                    style={
                        "backgroundColor": "#FFF",
                        "border": "2px solid #2d3561",
                        "borderRadius": "10px",
                        "padding": "20px 22px",
                        "boxShadow": "0 2px 10px rgba(45,53,97,0.1)",
                        "gridColumn": "1 / -1",
                    },
                    children=[
                        html.Div(
                            style={"display": "flex", "alignItems": "center",
                                   "gap": "10px", "marginBottom": "4px"},
                            children=[
                                html.Span("01", style={"fontSize": "10px", "color": "#2d3561",
                                                        "fontWeight": "700"}),
                                html.Span("NORMALIZED PRICE GROWTH",
                                          style={"fontSize": "11px", "fontWeight": "700",
                                                 "color": "#2d3561", "textTransform": "uppercase"}),
                                html.Span("← drag to select a time range",
                                          style={"fontSize": "10px", "color": "#AAB",
                                                 "marginLeft": "8px", "fontStyle": "italic"}),
                            ],
                        ),
                        html.P("Starting from 100 — who grew the most? Tesla rose over 1500% from its 2015 baseline.",
                               style={"fontSize": "11px", "color": "#888", "margin": "0 0 12px"}),
                        dcc.Graph(id="chart-normalized",
                                  config={"displayModeBar": True,
                                          "modeBarButtonsToRemove": ["toImage", "lasso2d"],
                                          "scrollZoom": False},
                                  style={"height": "280px"}),
                    ],
                ),

                card(2, "Average Daily Trading Volume",
                     "Apple trades 120M+ shares/day — 80x more than Google. Updates with brushed range.",
                     "chart-volume"),
                card(3, "Daily Volatility (30-day rolling avg)",
                     "Tesla & Zoom show 2–4x higher price swings. COVID-19 spike visible in early 2020.",
                     "chart-volatility"),
                card(4, "Annual Return % by Company",
                     "Tesla's 2020 return exceeded 700%. Updates with brushed range.",
                     "chart-returns"),
            ],
        ),

        # Key Insights
        html.Div(
            style={"padding": "0 44px 32px"},
            children=[
                html.Div(
                    style={"display": "grid", "gridTemplateColumns": "repeat(4, 1fr)", "gap": "14px"},
                    children=[
                        html.Div(
                            style={"backgroundColor": "#FFF", "borderRadius": "10px",
                                   "padding": "18px 20px", "border": "1px solid #E8EAF0",
                                   "borderTop": f"3px solid {color}"},
                            children=[
                                html.Div(f"{num:02d}  {title}",
                                         style={"fontSize": "10px", "fontWeight": "700",
                                                "color": "#333", "marginBottom": "8px",
                                                "textTransform": "uppercase"}),
                                html.P(text, style={"fontSize": "11px", "color": "#666",
                                                    "lineHeight": "1.7", "margin": 0}),
                            ],
                        )
                        for num, title, text, color in [
                            (1, "Relative Growth",
                             "Tesla grew over 1500% from its 2015 baseline. Most FAANG stocks grew 300–500%, still exceptional compared to traditional markets.",
                             "#2d3561"),
                            (2, "Liquidity",
                             "Apple trades over 120M shares per day — 2.5x more than Tesla and 80x more than Google, signaling strong institutional interest.",
                             "#E8771A"),
                            (3, "Volatility",
                             "Tesla shows 2–4x higher daily price swings vs. stable companies. A sharp spike in early 2020 marks the COVID-19 market shock.",
                             "#E50914"),
                            (4, "Performance",
                             "Tesla's 2020 return exceeded 700% — driven by S&P 500 inclusion and EV hype. No other company came close in any single year.",
                             "#34A853"),
                        ]
                    ],
                ),
            ],
        ),

        # Footer
        html.Div(
            style={"padding": "14px 44px", "borderTop": "1px solid #E8EAF0",
                   "fontSize": "10px", "color": "#BBB", "backgroundColor": "#FFF"},
            children="Data: FAANG Complete Stock Data + Historical Stock Price of 10 Popular Companies · Kaggle · 2015–2021",
        ),
    ],
)


@app.callback(
    Output("brush-range", "data"),
    Input("chart-normalized", "relayoutData"),
    State("brush-range", "data"),
)
def store_brush(relayout_data, current):
    if not relayout_data:
        return current
    if "xaxis.range[0]" in relayout_data and "xaxis.range[1]" in relayout_data:
        return {"start": relayout_data["xaxis.range[0]"],
                "end":   relayout_data["xaxis.range[1]"]}
    if "xaxis.autorange" in relayout_data:
        return None
    return current


@app.callback(
    Output("chart-normalized", "figure"),
    Output("chart-volume",     "figure"),
    Output("chart-volatility", "figure"),
    Output("chart-returns",    "figure"),
    Input("company-filter", "value"),
    Input("brush-range",    "data"),
)
def update(companies, brush):
    if not companies:
        e = go.Figure()
        e.update_layout(**CHART_BASE)
        return e, e, e, e

    df_all = all_df[all_df["Company"].isin(companies)].copy()

    if brush and brush.get("start") and brush.get("end"):
        bs = pd.to_datetime(brush["start"])
        be = pd.to_datetime(brush["end"])
        df_br = df_all[(df_all["Date"] >= bs) & (df_all["Date"] <= be)]
        brushed = True
    else:
        df_br = df_all
        brushed = False

    # Chart 1 — Normalized price
    fig1 = go.Figure()
    START_DATE = pd.Timestamp("2015-01-01")
    for c in companies:
        cdf = df_all[df_all["Company"] == c].sort_values("Date").copy()
        cdf = cdf[cdf["Date"] >= START_DATE].reset_index(drop=True)
        if len(cdf) == 0:
            continue
        cdf["Norm"] = cdf["Close"] / cdf["Close"].iloc[0] * 100
        fig1.add_trace(go.Scatter(
            x=cdf["Date"], y=cdf["Norm"], name=c, mode="lines",
            line=dict(color=COLORS[c], width=2),
            hovertemplate="%{y:.1f}<extra>" + c + "</extra>",
        ))
    fig1.update_layout(**{**CHART_BASE, "dragmode": "zoom"})
    fig1.update_yaxes(title_text="Index (start=100)", title_font=dict(size=10))
    fig1.add_hline(y=100, line_color="#DDD", line_width=1, line_dash="dot")
    if brushed:
        fig1.add_vrect(x0=bs, x1=be, fillcolor="rgba(45,53,97,0.07)",
                       line_color="#2d3561", line_width=1,
                       annotation_text="selected range",
                       annotation_position="top left",
                       annotation_font=dict(size=9, color="#2d3561"))

    # Chart 2 — Volume
    vol = df_br.groupby("Company")["Volume"].mean().reset_index().sort_values("Volume")
    fig2 = go.Figure(go.Bar(
        x=vol["Volume"], y=vol["Company"], orientation="h",
        marker=dict(color=[COLORS[c] for c in vol["Company"]], opacity=0.85),
        text=[f"{v/1e6:.1f}M" for v in vol["Volume"]],
        textposition="outside", textfont=dict(size=10, color="#666"),
        hovertemplate="%{x:,.0f}<extra>%{y}</extra>",
    ))
    fig2.update_layout(**{**CHART_BASE, "showlegend": False})
    fig2.update_xaxes(title_text="Avg daily shares", title_font=dict(size=10))

    # Chart 3 — Volatility
    fig3 = go.Figure()
    START_DATE = pd.Timestamp("2015-01-01")
    for c in companies:
        cdf = df_all[df_all["Company"] == c].copy().sort_values("Date")
        cdf = cdf[cdf["Date"] >= START_DATE].reset_index(drop=True)
        if len(cdf) < 30:
            continue
        cdf["vol"] = (cdf["High"] - cdf["Low"]) / cdf["Close"] * 100
        cdf["vol_roll"] = cdf["vol"].rolling(30).mean()
        if brushed:
            cdf = cdf[(cdf["Date"] >= bs) & (cdf["Date"] <= be)]
        fig3.add_trace(go.Scatter(
            x=cdf["Date"], y=cdf["vol_roll"], name=c, mode="lines",
            line=dict(color=COLORS[c], width=2),
            hovertemplate="%{y:.2f}%<extra>" + c + "</extra>",
        ))
    fig3.update_layout(**CHART_BASE)
    fig3.update_yaxes(ticksuffix="%", title_text="Daily range %", title_font=dict(size=10))

    # Chart 4 — Annual returns
    returns = []
    START_DATE = pd.Timestamp("2015-01-01")
    for c in companies:
        cdf = df_br[df_br["Company"] == c].copy()
        cdf = cdf[cdf["Date"] >= START_DATE]
        cdf["Year"] = cdf["Date"].dt.year
        for year, ydf in cdf.groupby("Year"):
            ydf = ydf.sort_values("Date")
            if len(ydf) < 5:
                continue
            ret = (ydf["Close"].iloc[-1] - ydf["Close"].iloc[0]) / ydf["Close"].iloc[0] * 100
            returns.append({"Company": c, "Year": int(year), "Return": ret})
    ret_df = pd.DataFrame(returns)
    fig4 = go.Figure()
    for c in companies:
        cdf = ret_df[ret_df["Company"] == c]
        if cdf.empty:
            continue
        fig4.add_trace(go.Bar(
            x=cdf["Year"], y=cdf["Return"], name=c,
            marker_color=COLORS[c], opacity=0.85,
            hovertemplate="%{y:.1f}%<extra>" + c + "</extra>",
        ))
    fig4.update_layout(**{**CHART_BASE, "barmode": "group"})
    fig4.update_yaxes(ticksuffix="%", title_text="Annual return", title_font=dict(size=10))
    fig4.add_hline(y=0, line_color="#DDD", line_width=1)

    return fig1, fig2, fig3, fig4


if __name__ == "__main__":
    app.run(debug=False)
