# pyrefly: ignore [missing-import]
import streamlit as st
import pandas as pd
# pyrefly: ignore [missing-import]
import plotly.graph_objects as go
import math

from models.packet import Packet
from services.codex_service import CodexService
from services.tower_routing_service import TowerRoutingService
from services.latency_service import LatencyService
from dashboard.event_log import EventLog
from dashboard.transmission_adapter import TransmissionAdapter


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

        # Initialize session state for transmission persistence
        if "transmission_result" not in st.session_state:
            st.session_state.transmission_result = None

        # Check if routing parameters changed, clear result if so to prevent stale display
        res = st.session_state.transmission_result
        if res is not None:
            if (
                res["path"] != path
                or res["origin"] != origin
                or res["destination"] != destination
                or res["message"] != message
            ):
                st.session_state.transmission_result = None
                res = None

        if st.button(
            "Transmit Packet",
            key="transmit_packet_button",
            use_container_width=True
        ):

            # Create Packet
            packet = Packet(
                origin_id=origin,
                destination_id=destination,
                current_id=origin,
                payload=message
            )

            # Run Existing Simulator to capture console output
            sim_result = TransmissionAdapter.run(
                packet,
                path,
                universe,
                graph
            )

            # Store in session state
            st.session_state.transmission_result = {
                "packet": sim_result["packet"],
                "console": sim_result["console"],
                "path": path,
                "origin": origin,
                "destination": destination,
                "message": message,
                "universe": universe,
                "graph": graph
            }
            st.rerun()

        res = st.session_state.transmission_result
        if res is not None:
            st.success("Transmission Completed successfully")

            # Create Tabs
            tab_proof, tab_latency, tab_logs = st.tabs([
                "🛸 Multi-Hop Proof (M2)",
                "⏱️ Latency Component Breakdown (M3)",
                "📋 Raw Terminal & Packet Logs"
            ])

            # ------------------------------------------------------------
            # TAB 1: Multi-Hop Proof (M2)
            # ------------------------------------------------------------
            with tab_proof:
                st.markdown("### Multi-Hop Proof: Codex Translation & ASCII Return")
                st.markdown(
                    "Trace of the packet schema, base (codex) conversions, "
                    "and ASCII reconstruction at each hop."
                )

                current_payload = message
                path_nodes = res["path"]
                universe_obj = res["universe"]

                # Iterate hop-by-hop and trace
                for i in range(len(path_nodes) - 1):
                    current_name = path_nodes[i]
                    next_name = path_nodes[i + 1]

                    current_planet = next(
                        p for p in universe_obj.nodes
                        if p.id == current_name
                    )
                    next_planet = next(
                        p for p in universe_obj.nodes
                        if p.id == next_name
                    )

                    # Reconstruct preceding hops for packet_before schema trace
                    hops_so_far = []
                    for h_idx in range(i):
                        src_p = path_nodes[h_idx]
                        dst_p = path_nodes[h_idx + 1]
                        src_pl = next(
                            p for p in universe_obj.nodes
                            if p.id == src_p
                        )
                        dst_pl = next(
                            p for p in universe_obj.nodes
                            if p.id == dst_p
                        )
                        s_t, d_t = TowerRoutingService.find_closest_tower_pair(
                            src_pl,
                            dst_pl
                        )
                        hops_so_far.append({
                            "source_planet": src_p,
                            "destination_planet": dst_p,
                            "sender_tower": s_t.index,
                            "receiver_tower": d_t.index
                        })

                    packet_before = {
                        "origin_id": origin,
                        "destination_id": destination,
                        "current_id": current_name,
                        "payload": current_payload,
                        "hop_log": hops_so_far
                    }

                    # Perform conversions
                    encoded_payload = CodexService.encode_payload(
                        current_payload,
                        next_planet.codex
                    )
                    binary_stream = CodexService.serialize_to_binary(
                        encoded_payload
                    )
                    decoded_payload = CodexService.decode_payload(
                        encoded_payload,
                        next_planet.codex
                    )

                    # Tower pair
                    s_tower, d_tower = TowerRoutingService.find_closest_tower_pair(
                        current_planet,
                        next_planet
                    )

                    # State after hop
                    hops_after = hops_so_far + [{
                        "source_planet": current_name,
                        "destination_planet": next_name,
                        "sender_tower": s_tower.index,
                        "receiver_tower": d_tower.index
                    }]
                    packet_after = {
                        "origin_id": origin,
                        "destination_id": destination,
                        "current_id": next_name,
                        "payload": decoded_payload,
                        "hop_log": hops_after
                    }

                    # Visual display
                    with st.expander(
                        f"🪐 Hop {i+1}: {current_name} ➔ {next_name}",
                        expanded=True
                    ):

                        st.markdown(
                            f"**Step {i+1}.1: Initial Packet State at {current_name} (ASCII Payload)**"
                        )
                        st.json(packet_before)

                        st.markdown("---")
                        st.markdown(
                            f"**Step {i+1}.2: Interplanetary Transmission Conversion**"
                        )

                        col_codex, col_binary = st.columns(2)
                        with col_codex:
                            st.info(
                                f"**Codex Base {next_planet.codex} Translation**\n\n"
                                f"Encoded Payload:\n`{encoded_payload}`"
                            )
                        with col_binary:
                            st.warning(
                                f"**Serialized Binary Stream**\n\n"
                                f"Binary Bits:\n`{binary_stream}`"
                            )

                        st.markdown("---")
                        st.markdown(
                            f"**Step {i+1}.3: Internal Transit at {next_planet.id} (Return to ASCII)**"
                        )
                        st.success(
                            f"**Decoded ASCII Payload:** `{decoded_payload}`"
                        )

                        st.markdown(
                            f"**Step {i+1}.4: Final Packet State at {next_name}**"
                        )
                        st.json(packet_after)

                    current_payload = decoded_payload

            # ------------------------------------------------------------
            # TAB 2: Latency Component Breakdown (M3)
            # ------------------------------------------------------------
            with tab_latency:
                st.markdown("### Component Latency Breakdown")
                st.markdown(
                    "Detailed breakdown of latencies for each communication hop, "
                    "including internal fiber routing, tower processing, atmospheric refraction, and void travel."
                )

                # Calculate breakdowns for all hops
                path_nodes = res["path"]
                universe_obj = res["universe"]
                metadata = universe_obj.universe_metadata

                hop_breakdowns = []
                for i in range(len(path_nodes) - 1):
                    current_planet = next(
                        p for p in universe_obj.nodes
                        if p.id == path_nodes[i]
                    )
                    next_planet = next(
                        p for p in universe_obj.nodes
                        if p.id == path_nodes[i + 1]
                    )
                    s_tower, d_tower = TowerRoutingService.find_closest_tower_pair(
                        current_planet,
                        next_planet
                    )

                    breakdown = LatencyService.calculate_detailed_breakdown(
                        current_planet,
                        next_planet,
                        s_tower.index,
                        d_tower.index,
                        metadata
                    )
                    hop_breakdowns.append({
                        "hop_label": f"{current_planet.id} ➔ {next_planet.id}",
                        **breakdown
                    })

                # Create components sum
                total_fiber = sum(
                    b["subsurface_fiber"] for b in hop_breakdowns
                )
                total_tower = sum(
                    b["tower_delay"] for b in hop_breakdowns
                )
                total_atmosphere = sum(
                    b["atmosphere_total"] for b in hop_breakdowns
                )
                total_void = sum(
                    b["void_transmission"] for b in hop_breakdowns
                )
                total_latency = sum(
                    b["total"] for b in hop_breakdowns
                )

                # Show metrics
                m_col1, m_col2, m_col3, m_col4 = st.columns(4)
                m_col1.metric("Subsurface Fiber Transit", f"{total_fiber:.4f} s")
                m_col2.metric("Processing Tower Delay", f"{total_tower*1000:.2f} ms")
                m_col3.metric("Atmospheric Refraction", f"{total_atmosphere:.4f} s")
                m_col4.metric("Void Transmission", f"{total_void:.4f} s")

                # Show table
                table_data = []
                for hb in hop_breakdowns:
                    table_data.append({
                        "Hop": hb["hop_label"],
                        "Subsurface Fiber (s)": f"{hb['subsurface_fiber']:.6f}",
                        "Tower Delay (s)": f"{hb['tower_delay']:.6f}",
                        "Atmospheric Refraction (s)": f"{hb['atmosphere_total']:.6f}",
                        "Void Transmission (s)": f"{hb['void_transmission']:.6f}",
                        "Total Latency (s)": f"{hb['total']:.6f}"
                    })
                df = pd.DataFrame(table_data)
                st.table(df)

                # Show Pie Chart using Plotly
                labels = [
                    "Subsurface Fiber Transit",
                    "Processing Tower Delay",
                    "Atmospheric Refraction",
                    "Void Transmission"
                ]
                values = [
                    total_fiber,
                    total_tower,
                    total_atmosphere,
                    total_void
                ]

                fig = go.Figure(data=[go.Pie(
                    labels=labels,
                    values=values,
                    hole=.3,
                    marker=dict(colors=[
                        "#1f77b4",
                        "#aec7e8",
                        "#ff7f0e",
                        "#ffbb78"
                    ])
                )])
                fig.update_layout(
                    title="Component Latency Distribution for Full Route",
                    margin=dict(l=20, r=20, t=40, b=20),
                    height=350
                )
                st.plotly_chart(fig, use_container_width=True)

            # ------------------------------------------------------------
            # TAB 3: Raw Logs & JSON
            # ------------------------------------------------------------
            with tab_logs:
                st.subheader("Transmission Simulator Output")
                st.code(res["console"], language="text")

                st.subheader("Final Packet Schema JSON")
                st.json(res["packet"].model_dump())

                # Original Event log display
                EventLog.show(
                    res["packet"],
                    res["path"]
                )