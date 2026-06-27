import plotly.graph_objects as go

from dashboard.graph_converter import GraphConverter


class PlotlyGraph:

    @staticmethod
    def create(
    graph,
    active_path=None,
    failed_nodes=None
):

        pos = GraphConverter.get_positions(graph)

        edge_traces = []

        for source, destination in graph.edges():

            x0, y0 = pos[source]
            x1, y1 = pos[destination]

            color = "#888"
            width = 2

            if active_path:

                for i in range(len(active_path) - 1):

                    a = active_path[i]
                    b = active_path[i + 1]

                    if (
                        (source == a and destination == b)
                        or
                        (source == b and destination == a)
                    ):
                        color = "green"
                        width = 5

            edge_traces.append(
                go.Scatter(
                    x=[x0, x1],
                    y=[y0, y1],
                    mode="lines",
                    hoverinfo="none",
                    line=dict(
                        color=color,
                        width=width
                    )
                )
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
                size=20,
                color=[
                    "red"
                    if failed_nodes and node in failed_nodes
                    else "#1f77b4"
                    for node in graph.nodes()
                ]
            ),
            hovertemplate="%{text}<extra></extra>"
        )

        fig = go.Figure()

        for trace in edge_traces:
            fig.add_trace(trace)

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