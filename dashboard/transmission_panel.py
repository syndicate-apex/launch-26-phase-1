import streamlit as st

from models.packet import Packet
from simulator.transmission_simulator import (
    TransmissionSimulator
)

from dashboard.event_log import EventLog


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

        st.subheader("Packet Transmission")

        if st.button(
            "Transmit Packet",
            use_container_width=True
        ):

            # Create packet
            packet = Packet(
                origin_id=origin,
                destination_id=destination,
                current_id=origin,
                payload=message
            )

            # Run existing transmission simulator
            TransmissionSimulator.transmit(
                packet=packet,
                path=path,
                universe=universe,
                graph=graph
            )

            st.success("Transmission Completed")

            # ----------------------------------
            # Final Packet
            # ----------------------------------

            st.subheader("Final Packet")

            st.json(packet.__dict__)

            # ----------------------------------
            # Hop Log
            # ----------------------------------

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

            # ----------------------------------
            # Event Log
            # ----------------------------------

            EventLog.show(
                packet,
                path
            )