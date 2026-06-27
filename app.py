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

    if "graph" not in st.session_state:
        st.session_state.graph = None

    if "path" not in st.session_state:
        st.session_state.path = None

    if "latency" not in st.session_state:
        st.session_state.latency = None

    if "failed_nodes" not in st.session_state:
        st.session_state.failed_nodes = []

    # ---------------------------------------
    # Load Backend
    # ---------------------------------------

    universe, graph = load_backend()

    if "original_graph" not in st.session_state:
        st.session_state.original_graph = graph

    if st.session_state.graph is None:
        st.session_state.graph = st.session_state.original_graph.copy()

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

        st.session_state.graph = (
            st.session_state.original_graph.copy()
        )

        st.session_state.failed_nodes = []

        path, latency = (
            RoutingService.find_lowest_latency_path(
                st.session_state.graph,
                origin,
                destination
            )
        )

        st.session_state.path = path
        st.session_state.latency = latency

    # ---------------------------------------
    # Dashboard Metrics
    # ---------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Planets",
            st.session_state.graph.number_of_nodes()
        )

    with col2:

        st.metric(
            "Communication Links",
            st.session_state.graph.number_of_edges()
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
            st.session_state.graph,
            active_path=st.session_state.path,
            failed_nodes=st.session_state.failed_nodes
        )

        st.plotly_chart(
            figure,
            use_container_width=True
        )

    with right:

        if st.session_state.path:

            RoutePanel.show(
                st.session_state.path,
                st.session_state.latency
            )

            PacketPanel.show(
                origin,
                destination,
                message,
                st.session_state.path,
                st.session_state.latency
            )

            failed_node, simulate = (
                ChaosPanel.show(st.session_state.path)
            )

            if simulate:
            
                failed_graph = RoutingService.disable_node(
                    st.session_state.graph,
                    failed_node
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

                    st.session_state.graph = failed_graph
                    st.session_state.path = new_path
                    st.session_state.latency = new_latency
                    st.session_state.failed_nodes = [failed_node]

                    st.rerun()

            TransmissionPanel.show(
                origin,
                destination,
                message,
                st.session_state.path,
                universe,
                st.session_state.graph
            )

            StatisticsPanel.show(
                st.session_state.graph,
                st.session_state.path,
                st.session_state.latency
            )

if __name__ == "__main__":
    main()