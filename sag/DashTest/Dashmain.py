# Run this app with `python app.py` and
# visit http://127.0.0.1:8050/ in your web browser.
import dash_draggable
from dash import Dash, dcc, html, dash_table
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from dash import Dash, html, Input, Output, callback
from dash.exceptions import PreventUpdate

app = Dash()

colors = {
    'background': '#226c29',
    'text': '#ffffff'
}
df = pd.read_csv("D:\Downloads\\nobel_prize_by_winner.csv", encoding='latin-1')

# добавить dropdown menu and radio button и разные типы графиков. Переписать на callback
# Посмотреть как работает и улучшить красивости страницы

# Layout configuration for draggable items
layouts = {
    "lg": [
        {"i": "table-container", "x": 20, "y": 30, "w": 400, "h": 470, "minH": 400, "minW": 470, "static": False},
        {"i": "simple-pie-chart-container", "x": 0, "y": 0, "w": 400, "h": 470, "minH": 400, "minW": 470},
        {"i": "gender-pie-chart-container", "x": 0, "y": 0, "w": 400, "h": 470, "minH": 400, "minW": 470},
        {"i": "graph-container", "x": 0, "y": 0, "w": 400, "h": 470, "minH": 400, "minW": 470},
        {"i": "scatterplot-container", "x": 0, "y": 0, "w": 400, "h": 470, "minH": 400, "minW": 470},
        {"i": "map-container", "x": 0, "y": 0, "w": 400, "h": 470, "minH": 400, "minW": 470},
        # {"i": "graph-container", "x": 3, "y": 0, "w": 66, "h": 40}
    ]
}


@callback(
    Output('gender-ratio-pie-chart', 'figure'),
    Input('show-secret', 'n_clicks'))
def gender_ratio_pie_chart(n_clicks):
    if n_clicks is None:
        raise PreventUpdate
    else:
        data_counts = df["gender"].dropna().value_counts()
        fig = px.pie(
            names=data_counts.index.tolist(),  # Unique answers
            values=data_counts.values.tolist(),  # Count of each answer
            title=f"Gender ratio",
            hole=.3
        )

        return fig


@callback(Output('category-ratio-pie-chart', 'figure'),
          Input('update-pie-chart-button', 'n_clicks'))
def category_ratio_pie_chart(n_clicks):
    if n_clicks is None:
        raise PreventUpdate
    else:
        data_counts = df["category"].dropna().value_counts()
        fig = px.pie(
            names=data_counts.index.tolist(),  # Unique answers
            values=data_counts.values.tolist(),  # Count of each answer
            title=f"Category ratio",
        )

        return fig


@app.callback(
    Output("scatter-plot", "figure"),
    Input("range-slider", "value"))
def scatter_plot_by_year_category_ratio(slider_range):
    low, high = slider_range
    mask = (df['year'] > low) & (df['year'] < high)
    # category_count = df["category"]["year"].dropna().value_counts()

    fig = px.scatter(
        df[mask], x="category", y="gender",
        color="category",
        hover_data=["year"],
        marginal_x="histogram",
        marginal_y="rug")
    return fig


app.layout = html.Div([
    html.H1("Dash Draggable"),
    # dash_draggable.GridLayout(
    html.Div(
        # id="draggable-layout",
        # layouts=layouts,
        children=[
            # data table
            html.Div(
                id="table-container",
                children=[
                    html.H3("DataTable"),
                    dash_table.DataTable(
                        id="data-table",
                        data=df.to_dict("records"),
                        page_size=10
                    )
                ], style={}),

            # pie chart by field
            html.Div(
                id="gender-pie-chart-container",
                children=[html.H3("Category Ratio pie chart"),
                          html.Button('Update Pie Chart', id='update-pie-chart-button'),
                          dcc.Graph(id="category-ratio-pie-chart"),

                          ]),

            # scatter plot by years of getting
            html.Div([
                html.H4('Interactive scatter plot'),
                dcc.Graph(id="scatter-plot"),
                html.P("Filter by years:"),
                dcc.RangeSlider(
                    id='range-slider',
                    min=int(df['year'].describe()['min']),
                    max=int(df['year'].describe()['max']),
                    step=10,
                    marks={i: {
                        "label": str(i),
                        # "style": {"color": "blue"} if i % 5 == 0 else {"color": "gray"}
                        "style": {"color": "blue"}
                    } for i in range(int(df['year'].describe()['min']), int(df['year'].describe()['max']), 10)},
                    # without value parameter it will call an error TypeError: cannot unpack non-iterable NoneType object
                    value=[int(df['year'].min()), int(df['year'].max())],
                    tooltip={"style": {"color": "black"}},
                    className="my-range-slider"

                )], style={"color": "black"}),

            # simple pie chart with gender ratio
            html.Div(
                id="simple-pie-chart-container",
                children=[html.H3("Gender Ratio pie chart"),
                          html.Button('Click here to see pie chart with gender ratio', id='show-secret'),
                          html.Div(dcc.Graph(id='gender-ratio-pie-chart')),
                          ]),

            # ToDo:country map with category dropdown

            # html.Div(
            #     id="graph-container",
            #     children=[html.H3("Histogram"),
            #               dcc.Graph(figure=px.histogram(df, x='continent', y='lifeExp', histfunc='avg')),
            #               ]),

            # ToDo: bar + graph of correlation between those that are born in different years and with gender and with radio button of died, alive, all

            # html.Div(
            #     id="graph-container",
            #     children=[html.H3("Histogram"),
            #               dcc.Graph(figure=px.histogram(df, x='continent', y='lifeExp', histfunc='avg')),
            #               ]),

        ],
        style={
            "backgroundColor": colors["background"],
            "width": "100%",
            "height": "100%",
            "overflowX": "auto",
            "overflowY": "auto"
        }
    ),

    # html.Footer("Hello world!", draggable=False)],
    html.Footer("Hello world!")],
    style={
        "backgroundColor": colors["background"],
        "width": "100%",
        "height": "100%",
        "overflowX": "auto",
        "overflowY": "auto"},
    # isDraggable=True,
    # isResizable=True
)

# "overflow": "auto" – Meaning and Usage in CSS
# The overflow property in CSS controls how content behaves when it exceeds the size of its container.
# When overflow: auto is applied, the browser adds a scrollbar only if the content overflows the container.
# If the content fits → No scrollbar appears.
# If the content is too large → A scrollbar appears automatically.
#
#


if __name__ == '__main__':
    app.run(debug=True)
