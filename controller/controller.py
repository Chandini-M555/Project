from app_logger import logger


class SignalController:
    """
    Handles the operation of a signal by controlling
    its green time and logging the activity
    """

    def operate(self, signal: object) -> None:
        """
        Operates the given signal

        """
        logger.info(f"SignalController started for {signal.signal_type()}")
        time: int = signal.green_time()
        logger.info(f"{signal.signal_type()} ----> Green for {time} seconds")
        logger.info("SignalController operation completed")