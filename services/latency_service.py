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

    @staticmethod
    def calculate_detailed_breakdown(
            source: Planet,
            destination: Planet,
            source_exit_tower: int,
            destination_entry_tower: int,
            metadata: UniverseMetadata
    ) -> dict:
        """
        Calculate latency breakdown into specific components (M3):
        - Subsurface Fiber Transit
        - Processing Tower Delay
        - Atmospheric Refraction
        - Void Transmission
        """

        # 1. Source internal fiber & tower delay (entry at tower 0, exit at source_exit_tower)
        total_towers_s = source.active_towers
        clockwise_s = abs(source_exit_tower - 0)
        ccw_s = total_towers_s - clockwise_s
        segments_s = min(clockwise_s, ccw_s)
        circumference_s = 2 * math.pi * source.radius_km
        arc_distance_s = circumference_s * segments_s / total_towers_s
        fiber_time_s = arc_distance_s / (metadata.fiber_speed_fraction * metadata.speed_of_light_kms)
        tower_hits_s = 1 if source_exit_tower == 0 else (segments_s + 1)
        tower_delay_s = (tower_hits_s * metadata.tower_processing_delay_ms) / 1000

        # 2. Destination internal fiber & tower delay (entry at destination_entry_tower, exit at tower 0)
        total_towers_d = destination.active_towers
        clockwise_d = abs(0 - destination_entry_tower)
        ccw_d = total_towers_d - clockwise_d
        segments_d = min(clockwise_d, ccw_d)
        circumference_d = 2 * math.pi * destination.radius_km
        arc_distance_d = circumference_d * segments_d / total_towers_d
        fiber_time_d = arc_distance_d / (metadata.fiber_speed_fraction * metadata.speed_of_light_kms)
        tower_hits_d = 1 if destination_entry_tower == 0 else (segments_d + 1)
        tower_delay_d = (tower_hits_d * metadata.tower_processing_delay_ms) / 1000

        # Subsurface fiber total
        subsurface_fiber = fiber_time_s + fiber_time_d

        # Tower delay total
        tower_delay = tower_delay_s + tower_delay_d

        # 3. Atmospheric refraction delay
        atmosphere_s = (source.atmosphere_thickness_km * source.refraction_index) / metadata.speed_of_light_kms
        atmosphere_d = (destination.atmosphere_thickness_km * destination.refraction_index) / metadata.speed_of_light_kms
        atmosphere_total = atmosphere_s + atmosphere_d

        # 4. Void transmission delay
        void_distance = LatencyService.calculate_void_distance(source, destination, metadata)
        void_transmission = void_distance / metadata.speed_of_light_kms

        total = subsurface_fiber + tower_delay + atmosphere_total + void_transmission

        return {
            "subsurface_fiber": subsurface_fiber,
            "tower_delay": tower_delay,
            "atmosphere_total": atmosphere_total,
            "void_transmission": void_transmission,
            "total": total
        }

        
    