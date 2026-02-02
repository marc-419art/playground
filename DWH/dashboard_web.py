#!/usr/bin/env python
"""
Dashboard Web Interactif - Routes Aériennes Mondiales
Utilise Dash (Flask) + Plotly pour créer une application web interactive
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from dash import Dash, dcc, html, callback, Input, Output
import sqlite3
from pathlib import Path

# ==================== CONFIGURATION ====================
DB_PATH = Path('/home/marc-aurele/jupyter/DWH/data/03_final/final_data.db')
conn = sqlite3.connect(str(DB_PATH))

# Charger les données
dim_compagnies = pd.read_sql('SELECT * FROM dim_compagnies', conn)
dim_aeroport = pd.read_sql('SELECT * FROM dim_aeroport', conn)
fact_routes = pd.read_sql('SELECT * FROM fact_routes', conn)

# ==================== PRÉPARATION DES DONNÉES ====================

# Top Airlines
top_airlines = fact_routes.groupby('airline_id').size().reset_index(name='count_routes')
top_airlines = top_airlines.merge(dim_compagnies[['Airline ID', 'Name', 'Country']], 
                                   left_on='airline_id', right_on='Airline ID')
top_airlines = top_airlines.sort_values('count_routes', ascending=False).head(20)

# Top Airports
source_routes = fact_routes.groupby('source_airport_id').size().reset_index(name='routes')
dest_routes = fact_routes.groupby('destination_airport_id').size().reset_index(name='routes')
source_routes.columns = ['Airport ID', 'routes']
dest_routes.columns = ['Airport ID', 'routes']

airport_connectivity = pd.concat([source_routes, dest_routes], ignore_index=True)
airport_connectivity = airport_connectivity.groupby('Airport ID')['routes'].sum().reset_index()
airport_connectivity = airport_connectivity.merge(dim_aeroport[['Airport ID', 'Name', 'City', 'Country']], on='Airport ID')
airport_connectivity = airport_connectivity.sort_values('routes', ascending=False).head(20)

# Distribution des routes
direct_routes = len(fact_routes[fact_routes['num_stops'] == 0])
connecting_routes = len(fact_routes[fact_routes['num_stops'] > 0])

# Top countries
top_countries = dim_compagnies['Country'].value_counts().head(10)

# ==================== INITIALISER L'APP DASH ====================
app = Dash(__name__)
app.title = "Dashboard Routes Aériennes"

# ==================== LAYOUT ====================
app.layout = html.Div([
    # Header
    html.Div([
        html.Div([
            html.H1("✈️ Dashboard Routes Aériennes Mondiales", className="title"),
            html.P("Visualisations interactives des données de routes aériennes", className="subtitle")
        ], className="header-content")
    ], className="header", style={
        'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'color': 'white',
        'padding': '30px',
        'textAlign': 'center',
        'marginBottom': '30px',
        'borderRadius': '10px'
    }),

    # Stats
    html.Div([
        html.Div([
            html.H3(f"{len(dim_compagnies):,}", style={'color': '#667eea', 'margin': '0'}),
            html.P("Compagnies Aériennes", style={'margin': '0'})
        ], className="stat-box", style={'flex': '1', 'textAlign': 'center', 'padding': '20px', 'background': '#f8f9fa', 'borderRadius': '8px', 'margin': '10px'}),
        
        html.Div([
            html.H3(f"{len(dim_aeroport):,}", style={'color': '#667eea', 'margin': '0'}),
            html.P("Aéroports", style={'margin': '0'})
        ], className="stat-box", style={'flex': '1', 'textAlign': 'center', 'padding': '20px', 'background': '#f8f9fa', 'borderRadius': '8px', 'margin': '10px'}),
        
        html.Div([
            html.H3(f"{len(fact_routes):,}", style={'color': '#667eea', 'margin': '0'}),
            html.P("Routes Aériennes", style={'margin': '0'})
        ], className="stat-box", style={'flex': '1', 'textAlign': 'center', 'padding': '20px', 'background': '#f8f9fa', 'borderRadius': '8px', 'margin': '10px'}),
        
        html.Div([
            html.H3("276", style={'color': '#667eea', 'margin': '0'}),
            html.P("Pays Couverts", style={'margin': '0'})
        ], className="stat-box", style={'flex': '1', 'textAlign': 'center', 'padding': '20px', 'background': '#f8f9fa', 'borderRadius': '8px', 'margin': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-around', 'marginBottom': '30px', 'flexWrap': 'wrap'}),

    # Graphiques
    html.Div([
        html.Div([
            html.H2("🛫 Top 20 Compagnies Aériennes"),
            dcc.Graph(id='airlines-chart')
        ], style={'marginBottom': '30px', 'background': 'white', 'padding': '20px', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),

        html.Div([
            html.H2("🌍 Top 20 Aéroports Connectés"),
            dcc.Graph(id='airports-chart')
        ], style={'marginBottom': '30px', 'background': 'white', 'padding': '20px', 'borderRadius': '8px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),

        html.Div([
            html.Div([
                html.H2("✈️ Distribution des Routes"),
                dcc.Graph(id='routes-dist-chart')
            ], style={'flex': '1', 'marginRight': '20px'}),
            
            html.Div([
                html.H2("🌐 Top 10 Pays"),
                dcc.Graph(id='countries-chart')
            ], style={'flex': '1'})
        ], style={'display': 'flex', 'marginBottom': '30px', 'gap': '20px'}),

    ], style={'maxWidth': '1400px', 'margin': '0 auto', 'padding': '20px'})

], style={'backgroundColor': '#f5f5f5', 'fontFamily': 'Arial, sans-serif', 'padding': '20px'})

# ==================== CALLBACKS ====================

@app.callback(
    Output('airlines-chart', 'figure'),
    Input('airlines-chart', 'id')  # Dummy input
)
def update_airlines(dummy):
    fig = go.Figure(data=[
        go.Bar(
            y=top_airlines['Name'],
            x=top_airlines['count_routes'],
            orientation='h',
            marker=dict(
                color=top_airlines['count_routes'],
                colorscale='Viridis',
                showscale=False
            ),
            text=top_airlines['count_routes'],
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>Routes: %{x}<extra></extra>'
        )
    ])
    fig.update_layout(
        xaxis_title='Nombre de Routes',
        yaxis_title='',
        height=500,
        showlegend=False,
        template='plotly_white',
        margin=dict(l=0, r=0, t=0, b=0)
    )
    return fig

@app.callback(
    Output('airports-chart', 'figure'),
    Input('airports-chart', 'id')
)
def update_airports(dummy):
    fig = go.Figure(data=[
        go.Bar(
            y=airport_connectivity['Name'],
            x=airport_connectivity['routes'],
            orientation='h',
            marker=dict(
                color=airport_connectivity['routes'],
                colorscale='Blues',
                showscale=False
            ),
            text=airport_connectivity['routes'],
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>Connexions: %{x}<extra></extra>'
        )
    ])
    fig.update_layout(
        xaxis_title='Nombre de Connexions',
        yaxis_title='',
        height=500,
        showlegend=False,
        template='plotly_white',
        margin=dict(l=0, r=0, t=0, b=0)
    )
    return fig

@app.callback(
    Output('routes-dist-chart', 'figure'),
    Input('routes-dist-chart', 'id')
)
def update_routes_dist(dummy):
    fig = go.Figure(data=[
        go.Pie(
            labels=['Routes Directes', 'Routes avec Arrêts'],
            values=[direct_routes, connecting_routes],
            marker=dict(colors=['#2ecc71', '#e74c3c']),
            hovertemplate='<b>%{label}</b><br>Nombre: %{value}<extra></extra>'
        )
    ])
    fig.update_layout(
        height=400,
        template='plotly_white',
        margin=dict(l=0, r=0, t=0, b=0)
    )
    return fig

@app.callback(
    Output('countries-chart', 'figure'),
    Input('countries-chart', 'id')
)
def update_countries(dummy):
    fig = go.Figure(data=[
        go.Pie(
            labels=top_countries.index,
            values=top_countries.values,
            hovertemplate='<b>%{label}</b><br>Compagnies: %{value}<extra></extra>',
            textposition='inside',
            textinfo='label+percent'
        )
    ])
    fig.update_layout(
        height=400,
        template='plotly_white',
        margin=dict(l=0, r=0, t=0, b=0)
    )
    return fig

# ==================== LANCER L'APP ====================
if __name__ == '__main__':
    print("🚀 Démarrage du dashboard sur http://localhost:8050")
    app.run_server(debug=True, host='0.0.0.0', port=8050)
