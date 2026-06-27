import plotly.graph_objects as go

from dashboard.graph_converter import GraphConverter


class PlotlyGraph:

    @staticmethod
    def create(graph, universe):

        pos = GraphConverter.get_positions(universe)

        edge_x = []
        edge_y = []

        for source, destination in graph.edges():

            x0, y0 = pos[source]
            x1, y1 = pos[destination]

            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])

        edge_trace = go.Scatter(
            x=edge_x,
            y=edge_y,
            mode="lines",
            line=dict(width=2),
            hoverinfo="none"
        )

        node_x = []
        node_y = []
        node_text = []

        for node in graph.nodes():

            x, y = pos[node]

            node_x.append(x)
            node_y.append(y)

            node_text.append(node)

        node_trace = go.Scatter(
            x=node_x,
            y=node_y,
            mode="markers+text",
            text=node_text,
            textposition="top center",
            marker=dict(
                size=22
            ),
            hovertemplate="%{text}<extra></extra>"
        )

        fig = go.Figure()

        fig.add_trace(edge_trace)

        fig.add_trace(node_trace)

        fig.update_layout(

            showlegend=False,

            margin=dict(
                l=20,
                r=20,
                t=20,
                b=20
            ),

            xaxis=dict(
                visible=False
            ),

            yaxis=dict(
                visible=False
            )
        )

        return fig