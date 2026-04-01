from dash import Dash, dcc, html
from dash.dependencies import Input, Output, State
import dash as dbc

from server import app


left_panel=html.Div(
    children=[
        # title
        html.Div([
            html.Span(
                children='Welcome to our demo!',
                style={'font-family': 'Inter-semibold', 'font-size': '28px'}
            ),
            html.Br(),
            html.Span(
                children='This is the emotion identification from text. This is my NLP assignment 2',
                style={'font-family': 'Inter-regular', 'font-size': '18px', 'word-wrap': 'break-word'}
            ),
        ],style={'width':'90%', 'margin-left': '5%'}),
        html.Div([
            html.Span(
                children="New to Dataset Daily? ",
                style={'color': 'grey', 'font-family': "Inter-reg"}
            ),
            html.Span(
                html.A("Sign Up", href="https://www.datasetdaily.com", target="__blank", style={'font-family': "Inter-reg", 'text-decoration': 'none', 'color': 'rgb(255, 115, 0)'}),
            )
        ],style={'margin-left': '5%', 'margin-top': '14px', 'font-size': '15px',}),
    ]
)

right_panel=html.Div(
    children=[
        html.Span(
            children='Dataset Daily NLP Demo Template',
            style={'font-family': 'Inter-semibold', 'font-size': '34px'}
        ),
        dcc.Textarea(
            id="input", 
            placeholder="Enter your text...",
            style={'margin-top': '14px'}
        ),
    ],style={'margin-left': '10%'},
)

