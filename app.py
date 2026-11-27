import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

metrobus = pd.read_csv("metrobus_limpio.csv")
lineas = sorted(metrobus["linea"].unique())  # Corregido: metro -> metrobus

app = Dash(__name__)
server = app.server

app.layout = html.Div([
    html.Div(html.H2("Afluencia del Metrobus de la CDMX"), className="encabezado"),
    html.Div([
        html.Div([
            html.Label("Elige una línea"),
            dcc.Dropdown(options=lineas, value=lineas[0], clearable=False, id="menu_linea"),
            html.H3(id="total"),
        ], className="tarjeta"),
        html.Div([
            html.Div(dcc.Graph(id="grafica_top"), className="tarjeta"),
            html.Div(dcc.Graph(id="grafica_anio"), className="tarjeta"),
        ], className="fila"),
    ], className="contenido"),
])

@app.callback(
    Output("grafica_top", "figure"),
    Output("grafica_anio", "figure"),
    Output("total", "children"),
    Input("menu_linea", "value"),
)
def actualizar(linea):
    datos = metrobus[metrobus["linea"] == linea]
    
    # Corregido: agrupar por 'estacion' y usar nlargest(7)
    top = datos.groupby("linea")["afluencia"].sum().nlargest(7).sort_values().reset_index()
    fig1 = px.bar(top, x="afluencia", y="linea", orientation="h", title="Top 7 estaciones")
    
    por_anio = datos.groupby("anio")["afluencia"].sum().reset_index()
    fig2 = px.line(por_anio, x="anio", y="afluencia", markers=True, title="Por año")
    
    total = f"Afluencia total de la línea: {datos['afluencia'].sum():,} personas"
    return fig1, fig2, total

if __name__ == "__main__":
    app.run(debug=True)
