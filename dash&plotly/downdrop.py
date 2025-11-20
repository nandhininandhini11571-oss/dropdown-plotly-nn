import dash
from dash import html, dcc, Input, Output
import plotly.express as px
import pandas as pd

df = pd.read_csv("employeedata.csv")
df.columns = ['State', 'Date', 'Frequency', 'Estimated_rate', 'Estimated_employed', 'Labour_rate', 'Area']
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
states_dropdown = [{"label": state, "value": state} for state in df["State"].unique() if pd.notnull(state)]

labour_market = dash.Dash(__name__)

# Layout with TWO graphs
labour_market.layout = html.Div([
    html.H1("Labour Market Report"),

    html.Label("Select State"),
    dcc.Dropdown(
        id="state_dd",
        options=states_dropdown,
        value='Andhra Pradesh'
    ),

    # TOP LINE CHART
    dcc.Graph(
        id="line_graph",
        style={"width": "100%", "height": "45vh"}
    ),

    # BOTTOM BAR CHART
    dcc.Graph(
        id="bar_graph",
        style={"width": "100%", "height": "45vh"}
    )
])


# ---------- LINE CHART CALLBACK ----------
@labour_market.callback(
    Output("line_graph", "figure"),
    Input("state_dd", "value")
)
def update_line(selected_state):
    value = df[df["State"] == selected_state]

    line_chart = px.line(
        value,
        x="Date",
        y="Estimated_rate",
        markers=True,
        title=f"Unemployment Rate Over Time - {selected_state}"
    )

    return line_chart


# ---------- BAR CHART CALLBACK  ----------
@labour_market.callback(
    Output("bar_graph", "figure"),
    Input("state_dd", "value")
)
def update_bar(selected_state):
    value = df[df["State"] == selected_state]

    
    value_2yrs = value[value["Date"].dt.year.isin([2019, 2020])]

    bar_chart = px.bar(
        value_2yrs,
        x="Date",
        y="Estimated_rate",
        color=value_2yrs["Date"].dt.year.astype(str),
        title=f"Unemployment Rate (2019 & 2020) - {selected_state}"
    )

    return bar_chart


if __name__ == "__main__":
    labour_market.run(debug=True)
