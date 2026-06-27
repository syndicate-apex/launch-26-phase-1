import streamlit as st


class PacketPanel:

    @staticmethod
    def show(
        origin,
        destination,
        message,
        path,
        latency
    ):

        st.subheader("📦 Packet Information")

        col1, col2 = st.columns(2)

        with col1:

            st.info(
                f"""
Origin

{origin}

Destination

{destination}
"""
            )

        with col2:

            st.info(
                f"""
Status

Ready

Latency

{latency:.6f} s
"""
            )

        st.text_area(
            "Payload",
            value=message,
            height=100,
            disabled=True
        )

        st.subheader("Route")

        st.success(
            " → ".join(path)
        )