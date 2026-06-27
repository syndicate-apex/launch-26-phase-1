import io
from contextlib import redirect_stdout

from simulator.transmission_simulator import (
    TransmissionSimulator
)


class TransmissionAdapter:

    @staticmethod
    def run(
        packet,
        path,
        universe,
        graph
    ):

        buffer = io.StringIO()

        with redirect_stdout(buffer):

            TransmissionSimulator.transmit(
                packet,
                path,
                universe,
                graph
            )

        console_output = buffer.getvalue()

        return {
            "packet": packet,
            "console": console_output
        }