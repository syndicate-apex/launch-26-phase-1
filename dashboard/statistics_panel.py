import streamlit as st


class StatisticsPanel:

    @staticmethod
    def show(
        graph,
        path,
        latency
    ):

        st.subheader("Network Statistics")

        total_distance = 0

        for i in range(len(path) - 1):

            total_distance += graph[
                path[i]
            ][
                path[i + 1]
            ]["distance_km"]

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Hop Count",
                len(path) - 1
            )

            st.metric(
                "Planets",
                graph.number_of_nodes()
            )

        with col2:

            st.metric(
                "Latency",
                f"{latency:.3f} s"
            )

            st.metric(
                "Distance",
                f"{total_distance:,.0f} km"
            )

        st.progress(100)