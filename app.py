import streamlit as st

from services.config_loader import ConfigLoader
from services.tower_service import TowerService
from services.graph_service import GraphService
from services.routing_service import RoutingService

from dashboard.graph_plotly import PlotlyGraph
from dashboard.controls import DashboardControls
from dashboard.route_panel import RoutePanel

from dashboard.packet_panel import PacketPanel

from dashboard.transmission_panel import (
    TransmissionPanel
)

from dashboard.statistics_panel import (
    StatisticsPanel
)

from dashboard.chaos_panel import ChaosPanel


def load_backend():

    loader = ConfigLoader(
        "config/universe-config.json"
    )

    universe = loader.load()

    for planet in universe.nodes:
        TowerService.generate_towers(planet)

    graph = GraphService.build_graph(
        universe
    )

    return universe, graph


def main():

    st.set_page_config(
        page_title="Relic Ring Protocol",
        page_icon="🛰",
        layout="wide"
    )

    st.title("🛰 Relic Ring Protocol")

    st.caption(
        "Interactive Visualization Plugin"
    )

    # ---------------------------------------
    # Load Backend
    # ---------------------------------------

    universe, graph = load_backend()

    st.success(
        "Backend Loaded Successfully"
    )

    # ---------------------------------------
    # Sidebar Controls
    # ---------------------------------------

    (
        origin,
        destination,
        message,
        find_route
    ) = DashboardControls.routing_controls(
        universe
    )

    # ---------------------------------------
    # Routing
    # ---------------------------------------

    path = None
    latency = None

    failed_nodes = []
    failed_graph = graph

    if find_route:

        path, latency = (
            RoutingService.find_lowest_latency_path(
                graph,
                origin,
                destination
            )
        )

    # ---------------------------------------
    # Dashboard Metrics
    # ---------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Planets",
            graph.number_of_nodes()
        )

    with col2:

        st.metric(
            "Communication Links",
            graph.number_of_edges()
        )

    with col3:

        st.metric(
            "Packets",
            "0"
        )

    st.divider()

    left, right = st.columns([2, 1])
    with left:

        st.subheader("Universe Network")

        figure = PlotlyGraph.create(
            graph,
            active_path=path,
            failed_nodes=failed_nodes
        )

        st.plotly_chart(
            figure,
            use_container_width=True
        )

    with right:

        if path:

            RoutePanel.show(
                path,
                latency
            )

            PacketPanel.show(
                origin,
                destination,
                message,
                path,
                latency
            )

            failed_node, simulate = (
                ChaosPanel.show(path)
            )

            if simulate:
            
                failed_graph = (
                    RoutingService.disable_node(
                        graph,
                        failed_node
                    )
                )

                new_path, new_latency = (
                    RoutingService.reroute_after_failure(
                        failed_graph,
                        origin,
                        destination
                    )
                )

                if new_path:

                    st.success(
                        f"Node '{failed_node}' failed."
                    )

                    st.info(
                        "New Route"
                    )

                    st.write(
                        " → ".join(new_path)
                    )

                    st.metric(
                        "New Latency",
                        f"{new_latency:.6f} s"
                    )

                    path = new_path
                    latency = new_latency

                    graph = failed_graph

                    failed_nodes = [failed_node]

            TransmissionPanel.show(
                origin,
                destination,
                message,
                path,
                universe,
                graph
            )

            StatisticsPanel.show(
                graph,
                path,
                latency
            )

if __name__ == "__main__":
    main()