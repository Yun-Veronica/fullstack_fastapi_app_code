# Run this app with `python app.py` and
# visit http://127.0.0.1:8050/ in your web browser.
import dash_draggable
from dash import Dash, dcc, html, dash_table
from dash.dependencies import Output, Input
import plotly.express as px
import pandas as pd

app = Dash()

colors = {
    'background': '#226c29',
    'text': '#ffffff'
}
# df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminder2007.csv')
df = pd.read_csv("D:\Downloads\Новая форма.csv", encoding="UTF-8")


# get("Знакомы ли вы с проблемой пищевых отходов и просроченных продуктов в магазинах?")
# shape
# values
# .dropna() - removes NaN values

# "graph", "figure" - отображение графика с приближением


# static site with plot
#
#
# #artifical data
# # assume you have a "long-form" data frame
# # see https://plotly.com/python/px-arguments/ for more options
#
# # df = pd.DataFrame({
# #     "Fruit": ["Apples", "Oranges", "Bananas", "Apples", "Oranges", "Bananas"],
# #     "Amount": [4, 1, 2, 2, 4, 5],
# #     "City": ["SF", "SF", "SF", "Montreal", "Montreal", "Montreal"]
# # })
#
# # fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")
#
# # my data based on 1 question
data_counts = df['Каким способом оплаты вы пользуетесь чаще всего? '].value_counts()
fig = px.pie(
    names=data_counts.index,  # Unique answers
    values=data_counts.values,  # Count of each answer
    title=f"Survey Results"
)


fig.update_layout(
    plot_bgcolor=colors['background'],
    paper_bgcolor=colors['background'],
    font_color=colors['text']
)


app.layout = html.Div(style={'backgroundColor': colors['background']}, children=[
    html.H1(
        children='Hello Dash',
        style={
            'textAlign': 'center',
            'color': colors['text']
        }
    ),

    html.Div(children='Dash: A web application framework for your data.', style={
        'textAlign': 'center',
        'color': colors['text']
    }),

    dcc.Graph(
        id='example',
        figure=fig
    )
])

# regular_table
# html.Div(children='My First App with Data', style={'backgroundColor': colors['background']}, draggable=True),
# dash_table.DataTable(data=df.to_dict('records'), page_size=10),
#
# html.Div(children='My First histogram with Data',
#          style={'backgroundColor': colors['background'], 'fontColor': colors['text']}, draggable=True),
# dcc.Graph(figure=px.histogram(df, x='continent', y='lifeExp', histfunc='avg'))


if __name__ == '__main__':
    app.run(debug=False)
