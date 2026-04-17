import pandas as pd
from dash import Dash, html, dcc
from plotly.express import line as px_line

# file location for dataset
FILE_LOCATION = "./outputdata.csv"

# colour theme 
THEME = {
    "background": "#F5F7FA",
    "graph_bg": "#E3EAF2",
    "accent": "#4A90E2",
    "text": "#1F2A44"
}

# read and organise dataset
dataset = pd.read_csv(FILE_LOCATION)
dataset = dataset.sort_values(by="date")

# initialise Dash application
app = Dash(__name__)

# function to style the graph
def build_chart(data_input):
    chart = px_line(data_input, x="date", y="sales", title="Pink Morsel Sales Over Time")
    chart.update_layout(
        plot_bgcolor=THEME["graph_bg"],
        paper_bgcolor=THEME["background"],
        font_color=THEME["text"],
        title_x=0.5  # centre title
    )
    return chart

# generate line graph
graph_component = dcc.Graph(
    id="sales_graph_display",
    figure=build_chart(dataset)
)

# create page title
page_title = html.H1(
    "Pink Morsel Visualiser",
    id="main_title",
    style={
        "backgroundColor": THEME["accent"],
        "color": "white",
        "padding": "15px",
        "borderRadius": "12px",
        "textAlign": "center"
    }
)

# structure layout
app.layout = html.Div(
    [
        page_title,
        graph_component
    ],
    style={
        "backgroundColor": THEME["background"],
        "padding": "20px"
    }
)

# run server if file is executed directly
if __name__ == '__main__':
    app.run()
