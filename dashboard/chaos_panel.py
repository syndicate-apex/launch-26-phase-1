import streamlit as st


class ChaosPanel:

    @staticmethod
    def show(path):

        st.subheader("Chaos Simulation")

        if len(path) <= 2:

            st.info("No intermediate node available for failure.")

            return None, False

        available_nodes = path[1:-1]

        failed_node = st.selectbox(
            "Select Node to Fail",
            available_nodes
        )

        simulate = st.button(
            "Simulate Failure",
            use_container_width=True
        )

        return failed_node, simulate