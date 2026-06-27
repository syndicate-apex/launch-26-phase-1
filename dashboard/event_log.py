from datetime import datetime

import streamlit as st


class EventLog:

    @staticmethod
    def show(packet, path):

        st.subheader("📜 Event Log")

        events = []

        timestamp = datetime.now().strftime("%H:%M:%S")

        events.append(
            f"{timestamp} | Packet Created"
        )

        events.append(
            f"{timestamp} | Route Selected"
        )

        for hop in packet.hop_log:

            events.append(
                f"{timestamp} | Leaving {hop['source_planet']}"
            )

            events.append(
                f"{timestamp} | Arrived at {hop['destination_planet']}"
            )

        events.append(
            f"{timestamp} | Transmission Completed"
        )

        for event in events:

            st.write(event)