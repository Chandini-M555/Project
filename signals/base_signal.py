from abc import ABC, abstractmethod
from app_logger import logger


class TrafficSignal(ABC):
    """
    Abstract base class for different types of traffic signals.
    """

    def __init__(self, vehicle_count: int) -> None:
        """
        Initializes the traffic signal with vehicle count.
        param vehicle_count: Number of vehicles waiting at the signal.
        """
        self._vehicle_count: int = vehicle_count
        logger.info(f"Traffic Signal created with vehicle count = {vehicle_count}")

    @abstractmethod
    def green_time(self) -> int:
        """
        Calculates and returns the green signal duration.

        Returns:
            int: Green signal time in seconds.
        """
        pass

    @abstractmethod
    def signal_type(self) -> str:
        """
        Returns the type of the traffic signal.

        Returns:
            str: Type of signal.
        """
        pass