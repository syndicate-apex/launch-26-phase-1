# services/input_service.py

from models.universe import Universe


class InputService:

    @staticmethod
    def display_available_planets(universe: Universe):

        print("\nAvailable Planets")
        print("-" * 30)

        for index, planet in enumerate(universe.nodes, start=1):
            print(f"{index}. {planet.id}")

    @staticmethod
    def get_origin_destination(universe: Universe):

        InputService.display_available_planets(universe)

        total_planets = len(universe.nodes)

        while True:

            try:
                origin_index = int(
                    input("\nSelect Origin Planet (number): ")
                )

                destination_index = int(
                    input("Select Destination Planet (number): ")
                )

                if not (1 <= origin_index <= total_planets):
                    raise ValueError

                if not (1 <= destination_index <= total_planets):
                    raise ValueError

                if origin_index == destination_index:
                    print(
                        "\nOrigin and destination cannot be the same."
                    )
                    continue

                origin = universe.nodes[origin_index - 1].id
                destination = universe.nodes[destination_index - 1].id

                return origin, destination

            except ValueError:

                print(
                    "\nInvalid selection. Please enter valid numbers."
                )

    @staticmethod
    def get_message():

        return input(
            "\nEnter Message to Send: "
        )
    
    @staticmethod
    def get_failed_node(universe, origin, destination):
    
        print("\nAvailable Nodes for Failure Simulation")
        print("-" * 40)
    
        available_nodes = []
    
        for planet in universe.nodes:
        
            # Do not allow failing source or destination
            if planet.id != origin and planet.id != destination:
            
                available_nodes.append(planet.id)
    
                print(
                    f"{len(available_nodes)}. {planet.id}"
                )
    
        while True:
        
            try:
            
                choice = int(
                    input(
                        "\nSelect Node to Fail (number): "
                    )
                )
    
                if 1 <= choice <= len(available_nodes):
                    return available_nodes[choice - 1]
    
                print("Invalid selection.")
    
            except ValueError:
                print("Please enter a valid number.")