import streamlit as st


class RoutePanel:

    @staticmethod
    def show(path, latency):

        st.subheader("Best Route")

        st.success(
            " → ".join(path)
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Hop Count",
                len(path) - 1
            )

        with col2:

            st.metric(
                "Latency (s)",
                f"{latency:.3f}"
            )