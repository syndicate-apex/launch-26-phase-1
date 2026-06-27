from models.packet import Packet
from services.codex_service import CodexService
from services.tower_routing_service import (
    TowerRoutingService
)


class TransmissionSimulator:

    @staticmethod
    def transmit(
            packet: Packet,
            path: list,
            universe,
            graph
    ):

        print("\n===== PACKET TRANSMISSION =====")

        print("\nInitial Packet")

        print(packet.model_dump())

        print("\nRoute:")

        print(" -> ".join(path))

        print("\nStarting Transmission...\n")

        # Travel hop by hop
        for i in range(len(path) - 1):

            current_planet_name = path[i]
            next_planet_name = path[i + 1]

            current_planet = next(
                p for p in universe.nodes
                if p.id == current_planet_name
            )

            next_planet = next(
                p for p in universe.nodes
                if p.id == next_planet_name
            )

            print("-" * 60)

            print(
                f"{current_planet.id}"
                f" -> "
                f"{next_planet.id}"
            )

            # Convert message into next hop codex

            encoded_payload = (
                CodexService.encode_payload(
                    packet.payload,
                    next_planet.codex
                )
            )

            print(
                f"\nEncoded "
                f"(Base {next_planet.codex}):"
            )

            print(encoded_payload)

            # Simulate binary transmission

            binary_stream = (
                CodexService.serialize_to_binary(
                    encoded_payload
                )
            )

            print("\nBinary Stream:")

            print(binary_stream)

            # Decode at destination

            decoded_message = (
                CodexService.decode_payload(
                    encoded_payload,
                    next_planet.codex
                )
            )

            print("\nDecoded Message:")

            print(decoded_message)

            # Find towers used

            source_tower, destination_tower = (
                TowerRoutingService.find_closest_tower_pair(
                    current_planet,
                    next_planet
                )
            )

            # Create hop record

            hop = (
                TowerRoutingService.create_hop_record(
                    current_planet,
                    next_planet,
                    source_tower,
                    destination_tower
                )
            )

            packet.hop_log.append(hop)

            packet.current_id = next_planet.id

            packet.payload = decoded_message

        print("\nTransmission Completed")

        print("\nFinal Packet")

        print(packet.model_dump())

        print("\nDelivered Message:")

        print(packet.payload)