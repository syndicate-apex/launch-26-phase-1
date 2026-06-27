import time

class PacketAnimation:

    @staticmethod
    def animate(path):

        print("\nPacket Journey\n")

        for node in path:

            print(f"Packet arrived at {node}")

            time.sleep(1)