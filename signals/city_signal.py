from signals.base_signal import TrafficSignal
from app_logger import logger

from config import (
    CITY_HIGH_TRAFFIC_TIME,
    CITY_LOW_GREEN_TIME,
    CITY_LOW_TRAFFIC_LIMIT
)


class CitySignal(TrafficSignal):
    """
    Implementation of TrafficSignal for city traffic conditions
    """

    def green_time(self) -> int:
        """
        Calculates green signal time based on vehicle count.

        Returns:
            int: Green signal duration in seconds.
        """
        logger.info("Calculating green time for the city signal")

        if self._vehicle_count < CITY_LOW_TRAFFIC_LIMIT:
            return CITY_LOW_GREEN_TIME

        return CITY_HIGH_TRAFFIC_TIME

    def signal_type(self) -> str:
        """
        Returns the type of the signal.

        Returns:
            str: Signal type.
        """
        return "City Signal"