from signals.city_signal import CitySignal
from signals.highway_signal import HighwaySignal
from controller.controller import SignalController
from app_logger import logger


"""
Main module to simulate traffic signal operations for city and highway environments.
"""


logger.info("Traffic Simulation Started")

controller: SignalController = SignalController()


citySignal: CitySignal = CitySignal(120)
highwaySignal: HighwaySignal = HighwaySignal(20)

controller.operate(citySignal)
controller.operate(highwaySignal)

logger.info("Simulation Completed")
