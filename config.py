"""
Configuration settings for logging and traffic signal timing for City and Highway
"""

# Logging info
LOG_DIR: str = "logs"
LOG_FILE: str = "traffic.log"

# City Signal
CITY_LOW_TRAFFIC_LIMIT: int = 20
CITY_LOW_GREEN_TIME: int = 30
CITY_HIGH_TRAFFIC_TIME: int = 60

# Highway
HIGHWAY_LOW_TRAFFIC_LIMIT: int = 30
HIGHWAY_LOW_GREEN_TIME: int = 45
HIGHWAY_HIGH_TRAFFIC_TIME: int = 90