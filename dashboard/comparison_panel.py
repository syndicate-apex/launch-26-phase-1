import streamlit as st


class ComparisonPanel:

    @staticmethod
    def show(
        original_path,
        original_latency,
        new_path,
        new_latency,
        failed_node,
        original_graph,
        new_graph
    ):

        st.subheader("Route Comparison")

        original_distance = 0

        for i in range(len(original_path) - 1):

            original_distance += original_graph[
                original_path[i]
            ][
                original_path[i + 1]
            ]["distance_km"]

        new_distance = 0

        for i in range(len(new_path) - 1):

            new_distance += new_graph[
                new_path[i]
            ][
                new_path[i + 1]
            ]["distance_km"]

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Original")

            st.write(" → ".join(original_path))

            st.metric(
                "Latency",
                f"{original_latency:.6f} s"
            )

            st.metric(
                "Distance",
                f"{original_distance:,.0f} km"
            )

            st.metric(
                "Hop Count",
                len(original_path) - 1
            )

        with col2:

            st.markdown("### After Failure")

            st.write(" → ".join(new_path))

            st.metric(
                "Latency",
                f"{new_latency:.6f} s"
            )

            st.metric(
                "Distance",
                f"{new_distance:,.0f} km"
            )

            st.metric(
                "Hop Count",
                len(new_path) - 1
            )

        st.divider()

        st.error(
            f"Failed Node : {failed_node}"
        )

        st.metric(
            "Latency Increase",
            f"+{new_latency-original_latency:.6f} s"
        )

        st.metric(
            "Extra Distance",
            f"+{new_distance-original_distance:,.0f} km"
        )