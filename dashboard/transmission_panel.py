import streamlit as st

from models.packet import Packet

from dashboard.event_log import EventLog
from dashboard.transmission_adapter import (
    TransmissionAdapter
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
            "Transmit Packet",
            key="transmit_packet_button",
            use_container_width=True
        ):

            # ----------------------------------
            # Create Packet
            # ----------------------------------

            packet = Packet(
                origin_id=origin,
                destination_id=destination,
                current_id=origin,
                payload=message
            )

            # ----------------------------------
            # Run Existing Simulator
            # ----------------------------------

            result = TransmissionAdapter.run(
                packet,
                path,
                universe,
                graph
            )

            packet = result["packet"]
            console = result["console"]

            st.success("Transmission Completed")

            # ----------------------------------
            # Transmission Console
            # ----------------------------------

            st.subheader("Transmission Console")

            st.code(
                console,
                language="text"
            )

            # ----------------------------------
            # Final Packet
            # ----------------------------------

            st.subheader("Final Packet")

            st.json(
                packet.model_dump()
            )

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