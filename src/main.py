"""
Main entry point to launch the disaster response system.

This module initializes and starts the multi-agent system for disaster response simulation.
"""

import logging
from src.core.environment import DisasterEnvironment
from src.agents.basic_agent import BasicAgent
from src.agents.sensor_agent import SensorAgent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/disaster_response.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def main():
    """Initialize and run the disaster response system."""
    logger.info("Starting Disaster Response System...")
    
    # Initialize environment
    environment = DisasterEnvironment()
    
    # Initialize agents
    basic_agent = BasicAgent("basic_responder@localhost", "password")
    sensor_agent = SensorAgent("sensor_monitor@localhost", "password")
    
    logger.info("System initialized successfully")
    
    # Start the system
    logger.info("System running...")


if __name__ == "__main__":
    main()
