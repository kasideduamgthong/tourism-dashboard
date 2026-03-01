import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd

# โหลดข้อมูล
df = pd.read_csv("data.csv")

app = dash.Dash(__name__)

app.layout = html.Div(
    [
        html.H1("Tourism Dashboard"),
        html.Label("Select Year (Filter by Year)"),
        dcc.Dropdown(
            id="year-dropdown",
            options=[{"label": y, "value": y} for y in sorted(df["year"].unique())],
            value=df["year"].min(),
        ),
        html.Label("Select Region (Filter by Region)"),
        dcc.Dropdown(
            id="region-dropdown",
            options=[{"label": r, "value": r} for r in df["region"].unique()],
            value=df["region"].unique()[0],
        ),
        dcc.Graph(id="line-chart", style={'height': '500px'}),
        dcc.Graph(id="bar-chart", style={'height': '500px'}),
        dcc.Graph(id="pie-chart", style={'height': '500px'}),
        html.Hr(),
        html.P(
            "Data Source: Tourism dataset provided for academic assignment.",
            style={'textAlign': 'center', 'fontSize': '14px'}
        ),
    ]
)


@app.callback(Output("line-chart", "figure"), Input("region-dropdown", "value"))
# Update line chart based on selected region
def update_line_chart(selected_region):
    filtered_df = df[df["region"] == selected_region]
    fig = px.line(
        filtered_df,
        x="year",
        y="per_travel",
        title=f"Trend in {selected_region}",
        markers=True,
        color_discrete_sequence=["#1f77b4"]
    )
    return fig


@app.callback(
    [Output("bar-chart", "figure"), Output("pie-chart", "figure")],
    Input("year-dropdown", "value"),
)
# Update bar and pie charts based on selected year
def update_bar_pie(selected_year):
    filtered_df = df[df["year"] == selected_year]

    bar_fig = px.bar(
        filtered_df,
        x="region",
        y="per_travel",
        title=f"Travel by Region in {selected_year}",
        color_discrete_sequence=["#2ecc71"]
    )

    pie_fig = px.pie(
        filtered_df,
        names="region",
        values="per_travel",
        title=f"Distribution in {selected_year}",
    )

    return bar_fig, pie_fig


if __name__ == "__main__":
    app.run_server(debug=True)
