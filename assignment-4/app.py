import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output
from pathlib import Path

# Load and prepare data
df = pd.read_csv(Path(__file__).parent / "coffee_shops_clean.csv")
df.columns = df.columns.str.strip()

df["Hour"] = pd.to_datetime(
    df["Time"], format="%I:%M %p", errors="coerce"
).dt.hour

df["Period"] = pd.cut(
    df["Hour"],
    bins=[-1, 11, 16, 23],
    labels=["Morning", "Afternoon", "Evening"]
)

periods = ["Morning", "Afternoon", "Evening"]
shops = sorted(df["Coffee Shop"].dropna().unique())

metrics = [
    "People Counted",
    "People Working",
    "Available Seats",
    "People in Line"
]

for column in metrics:
    df[column] = pd.to_numeric(df[column], errors="coerce")

colors = ["#52796F", "#C28B62", "#354F52"]

app = Dash(__name__)
app.title = "Coffee Shop Activity Explorer"

panel = {
    "backgroundColor": "white",
    "padding": "20px",
    "borderRadius": "14px",
    "boxShadow": "0 2px 10px #0000000D"
}

app.layout = html.Div([

    html.H1("Coffee Shop Activity Explorer",
            style={"marginBottom": "5px"}),

    html.P(
        "Exploring customer activity, study habits, "
        "seating availability and crowding across Chicago coffee shops.",
        style={"color": "#666"}
    ),

    html.Div([
        html.Div([
            html.Label("Coffee Shops"),
            dcc.Dropdown(
                id="shop-filter",
                options=[{"label": s, "value": s} for s in shops],
                value=shops,
                multi=True
            )
        ], style={"flex": "1"}),

        html.Div([
            html.Label("Time of Day"),
            dcc.Dropdown(
                id="period-filter",
                options=[{"label": p, "value": p} for p in periods],
                value=periods,
                multi=True
            )
        ], style={"flex": "1"}),

        html.Div([
            html.Label("Activity Metric"),
            dcc.Dropdown(
                id="metric-filter",
                options=[{"label": m, "value": m} for m in metrics],
                value="People Counted",
                clearable=False
            )
        ], style={"flex": "1"})

    ], style={**panel, "display": "flex", "gap": "20px",
              "flexWrap": "wrap"}),

    html.Button(
        "Reset Filters",
        id="reset",
        n_clicks=0,
        style={
            "marginTop": "15px",
            "padding": "10px 20px",
            "backgroundColor": "#52796F",
            "color": "white",
            "border": "none",
            "borderRadius": "8px",
            "cursor": "pointer"
        }
    ),

    html.Div(id="summary", style={
        "display": "flex",
        "gap": "15px",
        "margin": "20px 0",
        "flexWrap": "wrap"
    }),

    html.Div([
        html.Div([
            dcc.Graph(id="heatmap")
        ], style={**panel, "flex": "1", "minWidth": "300px"}),

        html.Div([
            dcc.Graph(id="comparison")
        ], style={**panel, "flex": "1", "minWidth": "300px"})

    ], style={"display": "flex", "gap": "20px",
              "flexWrap": "wrap"}),

    html.Div([
        dcc.Graph(id="seating")
    ], style={**panel, "marginTop": "20px"}),

    html.Div([
        html.H2("Interactive Crowding Analysis"),

        html.P(
            "Adjust the visitor-count threshold to explore "
            "how often each coffee shop reaches a selected activity level."
        ),

        dcc.Slider(
            id="threshold",
            min=0,
            max=max(1, int(df["People Counted"].max())),
            step=1,
            value=min(15, int(df["People Counted"].max())),
            tooltip={"always_visible": True}
        ),

        dcc.Graph(id="crowding"),

        html.P(
            "The threshold is an exploratory parameter, "
            "not an official measure of maximum capacity.",
            style={"color": "#666"}
        )

    ], style={**panel, "marginTop": "20px"}),

    html.Div([
        html.H2("Data Quality and Limitations"),
        html.P(id="quality"),
        html.P(
            "Observations are snapshots rather than continuous "
            "measurements. Missing time periods are not treated as zero. "
            "Available seats represent unoccupied seats, not total capacity."
        )
    ], style={**panel, "marginTop": "20px"}),

    html.P("CS 424 — Visualization & Visual Analytics | Assignment 4",
           style={"textAlign": "center", "color": "#777"})

], style={
    "fontFamily": "Arial, sans-serif",
    "backgroundColor": "#F4F2EE",
    "color": "#263D36",
    "padding": "30px",
    "maxWidth": "1400px",
    "margin": "auto"
})


@app.callback(
    Output("shop-filter", "value"),
    Output("period-filter", "value"),
    Output("metric-filter", "value"),
    Input("reset", "n_clicks"),
    prevent_initial_call=True
)
def reset_filters(n):
    return shops, periods, "People Counted"


@app.callback(
    Output("summary", "children"),
    Output("heatmap", "figure"),
    Output("comparison", "figure"),
    Output("seating", "figure"),
    Output("crowding", "figure"),
    Output("quality", "children"),
    Input("shop-filter", "value"),
    Input("period-filter", "value"),
    Input("metric-filter", "value"),
    Input("threshold", "value")
)
def update_dashboard(selected_shops, selected_periods,
                     metric, threshold):

    filtered = df[
        df["Coffee Shop"].isin(selected_shops or []) &
        df["Period"].isin(selected_periods or [])
    ].copy()

    def stat_card(label, value):
        return html.Div([
            html.P(label, style={"color": "#666"}),
            html.H2(value, style={"margin": "0"})
        ], style={**panel, "flex": "1"})

    def mean_label(column):
        value = filtered[column].mean()
        return "N/A" if pd.isna(value) else f"{value:.1f}"

    summary = [
        stat_card("Observations", len(filtered)),
        stat_card("Coffee Shops",
                  filtered["Coffee Shop"].nunique()),
        stat_card("Average Visitors",
                  mean_label("People Counted")),
        stat_card("Average Available Seats",
                  mean_label("Available Seats"))
    ]

    # Visualization 1: Heatmap
    heat_data = filtered.pivot_table(
        index="Coffee Shop",
        columns="Period",
        values=metric,
        aggfunc="mean",
        observed=True
    ).reindex(
        index=selected_shops or [],
        columns=selected_periods or []
    )

    heatmap = go.Figure(go.Heatmap(
        z=heat_data.values,
        x=heat_data.columns.tolist(),
        y=heat_data.index.tolist(),
        colorscale="Greens",
        zmin=0,
        zmax=max(1, df[metric].max()),
        hoverongaps=False,
        texttemplate="%{z:.1f}",
        hovertemplate=(
            "%{y}<br>%{x}<br>"
            "Average: %{z:.1f}<extra></extra>"
        ),
        colorbar={"title": "Average"}
    ))

    heatmap.update_layout(
        title=f"Average {metric} by Time of Day",
        template="plotly_white",
        xaxis_title="Time of Day",
        yaxis_title="Coffee Shop"
    )

    # Visualization 2: Coffee shop comparison
    comparison_data = filtered.groupby(
        ["Coffee Shop", "Period"], observed=True
    )[metric].agg(["mean", "count"]).reset_index()

    comparison = px.bar(
        comparison_data,
        x="Coffee Shop",
        y="mean",
        color="Period",
        barmode="group",
        category_orders={"Period": periods},
        color_discrete_sequence=colors,
        hover_data=["count"],
        labels={"mean": f"Average {metric}",
                "count": "Observations"},
        title=f"Comparing {metric} Across Coffee Shops"
    )

    # Visualization 3: Seating availability
    seating = px.scatter(
        filtered,
        x="People Counted",
        y="Available Seats",
        color="Coffee Shop",
        symbol="Period",
        hover_data=["Date", "Time", "People Working",
                    "People in Line"],
        color_discrete_sequence=colors,
        title="Customer Activity vs. Available Seating"
    )

    seating.update_traces(
        marker={"size": 11, "opacity": 0.75}
    )

    # Extra credit: Adjustable threshold analysis
    valid = filtered.dropna(
        subset=["People Counted"]
    ).copy()

    valid["Above Threshold"] = (
        valid["People Counted"] >= threshold
    )

    crowd_data = valid.groupby("Coffee Shop")[
        "Above Threshold"
    ].agg(["mean", "sum", "count"]).reset_index()

    crowd_data["Percentage"] = crowd_data["mean"] * 100

    crowding = px.bar(
        crowd_data,
        x="Coffee Shop",
        y="Percentage",
        color="Coffee Shop",
        color_discrete_sequence=colors,
        hover_data=["sum", "count"],
        title=f"Observations With At Least {threshold} Visitors",
        labels={
            "Percentage": "Observations (%)",
            "sum": "Observations meeting threshold",
            "count": "Total observations"
        }
    )

    crowding.update_yaxes(range=[0, 100])
    crowding.update_layout(showlegend=False)

    for fig in [comparison, seating, crowding]:
        fig.update_layout(template="plotly_white")

    inconsistent = (
        filtered["People Working"] >
        filtered["People Counted"]
    ).sum()

    quality = (
        f"The selected data contains {len(filtered)} observations. "
        f"{inconsistent} observations report more people working "
        "than total people counted. Working counts are retained "
        "as recorded and should be interpreted cautiously."
    )

    return summary, heatmap, comparison, seating, crowding, quality


if __name__ == "__main__":
    app.run(debug=False)

