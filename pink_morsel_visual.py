import pandas as pd
from dash import Dash, html, dcc
from plotly.express import line as px_line

# file location for dataset
FILE_LOCATION = "./outputdata.csv"

# read and organise dataset
dataset = pd.read_csv(FILE_LOCATION)
dataset = dataset.sort_values(by="date")

# initialise Dash application
app = Dash(__name__)

# generate line graph
sales_graph = px_line(dataset, x="date", y="sales", title="Pink Morsel Sales")
graph_component = dcc.Graph(
    id="sales_graph_display",
    figure=sales_graph
)

# create page title
page_title = html.H1(
    "Pink Morsel Visualizer",
    id="main_title"
)

# structure layout
app.layout = html.Div(
    [
        page_title,
        graph_component
    ]
)

# run server if file is executed directly
if __name__ == '__main__':
    app.run()
