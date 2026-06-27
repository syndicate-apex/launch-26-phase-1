import math

from models.planet import Planet
from models.universe import UniverseMetadata


class LatencyService:

    @staticmethod
    def calculate_void_distance(
            source: Planet,
            destination: Planet,
            metadata: UniverseMetadata
    ) -> float:
        """
        Calculate void distance between two planets.
        """

        center_distance = math.sqrt(
            (destination.x - source.x) ** 2 +
            (destination.y - source.y) ** 2
        )

        center_distance_km = (
            center_distance *
            metadata.coordinate_scale_unit_km
        )

        void_distance = (
            center_distance_km
            - (source.radius_km +
               source.atmosphere_thickness_km)
            - (destination.radius_km +
               destination.atmosphere_thickness_km)
        )

        return max(0, void_distance)
    
    @staticmethod
    def calculate_void_travel_time(
            source: Planet,
            destination: Planet,
            metadata: UniverseMetadata
    ) -> float:
        """
        Calculate interplanetary travel time.
        Returns seconds.
        """
        void_distance = (
            LatencyService.calculate_void_distance(
                source,
                destination,
                metadata
            )
        )
        total_distance = (
            source.atmosphere_thickness_km *
            source.refraction_index
            +
            destination.atmosphere_thickness_km *
            destination.refraction_index
            +
            void_distance
        )
        return (
            total_distance / metadata.speed_of_light_kms
        )
    

    @staticmethod
    def calculate_internal_transit_time(
            planet: Planet,
            entry_tower: int,
            exit_tower: int,
            metadata: UniverseMetadata
    ) -> float:
        """
        Calculate latency inside a planet.
        Returns seconds.
        """

        total_towers = planet.active_towers

        clockwise_segments = (
            abs(exit_tower - entry_tower)
        )

        counter_clockwise_segments = (
            total_towers - clockwise_segments
        )

        segments = min(
            clockwise_segments,
            counter_clockwise_segments
        )

        circumference = (
            2 * math.pi * planet.radius_km
        )

        arc_distance = (
            circumference *
            segments /
            total_towers
        )

        fiber_time = (
            arc_distance /
            (
                metadata.fiber_speed_fraction *
                metadata.speed_of_light_kms
            )
        )

        # Tower hits
        if entry_tower == exit_tower:
            tower_hits = 1
        else:
            tower_hits = segments + 1

        tower_delay = (
            tower_hits *
            metadata.tower_processing_delay_ms
        ) / 1000

        return fiber_time + tower_delay
    

    @staticmethod
    def calculate_total_hop_latency(
            source: Planet,
            destination: Planet,
            source_exit_tower: int,
            destination_entry_tower: int,
            metadata: UniverseMetadata
    ) -> dict:
        """
        Full latency breakdown.
        """

        source_internal = (
            LatencyService.calculate_internal_transit_time(
                source,
                0,
                source_exit_tower,
                metadata
            )
        )

        destination_internal = (
            LatencyService.calculate_internal_transit_time(
                destination,
                destination_entry_tower,
                0,
                metadata
            )
        )

        void_time = (
            LatencyService.calculate_void_travel_time(
                source,
                destination,
                metadata
            )
        )

        total = (
            source_internal
            + destination_internal
            + void_time
        )

        return {
            "source_internal": source_internal,
            "destination_internal": destination_internal,
            "void_time": void_time,
            "total": total
        }
        
    