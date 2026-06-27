import streamlit as st


class DashboardControls:

    @staticmethod
    def routing_controls(universe):

        st.sidebar.header("Routing")

        planets = [
            planet.id
            for planet in universe.nodes
        ]

        origin = st.sidebar.selectbox(
            "Origin Planet",
            planets
        )

        destination = st.sidebar.selectbox(
            "Destination Planet",
            planets,
            index=1
        )

        message = st.sidebar.text_input(
            "Message",
            "Hello Launch26"
        )

        route_button = st.sidebar.button(
            "Find Route",
            use_container_width=True
        )

        return (
            origin,
            destination,
            message,
            route_button
        )