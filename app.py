import streamlit as st

from services.config_loader import ConfigLoader
from services.tower_service import TowerService
from services.graph_service import GraphService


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

    universe, graph = load_backend()

    st.success(
        "Backend Loaded Successfully"
    )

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

    st.subheader("Loaded Planets")

    for planet in universe.nodes:

        st.write(
            f"🪐 {planet.id}"
        )


if __name__ == "__main__":
    main()