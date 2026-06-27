import streamlit as st

from models.packet import Packet
from simulator.transmission_simulator import (
    TransmissionSimulator
)


class TransmissionPanel:

    @staticmethod
    def show(
        origin,
        destination,
        message,
        path,
        universe,
        graph
    ):

        st.subheader("📡 Packet Transmission")

        if st.button(
            "🚀 Transmit Packet",
            use_container_width=True
        ):

            packet = Packet(
                origin_id=origin,
                destination_id=destination,
                current_id=origin,
                payload=message
            )

            TransmissionSimulator.transmit(
                packet=packet,
                path=path,
                universe=universe,
                graph=graph
            )

            st.success("Transmission Completed")

            st.subheader("Final Packet")

            st.json(packet.__dict__)

            st.subheader("Hop Log")

            for i, hop in enumerate(packet.hop_log, start=1):

                st.markdown(
                    f"""
### Hop {i}

**Source:** {hop['source_planet']}

**Destination:** {hop['destination_planet']}

**Sender Tower:** T{hop['sender_tower']}

**Receiver Tower:** T{hop['receiver_tower']}
"""
                )