/** ### this is a dummy project execution just for our understanding ###*/

import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# -----------------------
# Sample Data (from your report)
# -----------------------

# Vendor quotation data
vendor_data = pd.DataFrame({
    "Vendor": ["Vendor 100001", "Vendor 100002"],
    "Price_per_KG": [440, 455]
})

# P2P process stages
p2p_stages = [
    "PR", "RFQ", "Quotation", "PO",
    "Goods Receipt", "Invoice", "Payment"
]

stage_order = list(range(1, len(p2p_stages) + 1))

# Quantity flow
quantity_data = pd.DataFrame({
    "Stage": p2p_stages,
    "Quantity (KG)": [500, 500, 500, 500, 500, 500, 500]
})

# -----------------------
# Charts
# -----------------------

# Vendor price comparison
fig_vendor = px.bar(
    vendor_data,
    x="Vendor",
    y="Price_per_KG",
    title="Vendor Price Comparison (INR/KG)",
    text="Price_per_KG"
)

# Process flow line
fig_flow = px.line(
    x=stage_order,
    y=stage_order,
    markers=True,
    title="P2P Process Flow"
)

fig_flow.update_layout(
    xaxis=dict(tickmode='array', tickvals=stage_order, ticktext=p2p_stages),
    yaxis=dict(visible=False)
)

# Quantity tracking
fig_quantity = px.line(
    quantity_data,
    x="Stage",
    y="Quantity (KG)",
    markers=True,
    title="Material Flow Across P2P Cycle"
)

# -----------------------
# Dash App Layout
# -----------------------

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("SAP P2P Dashboard", style={'textAlign': 'center'}),

    html.Div([
        dcc.Graph(figure=fig_vendor)
    ]),

    html.Div([
        dcc.Graph(figure=fig_flow)
    ]),

    html.Div([
        dcc.Graph(figure=fig_quantity)
    ])
])

# -----------------------
# Run App
# -----------------------

if __name__ == '__main__':
    app.run(debug=True)