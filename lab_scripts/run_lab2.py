"""
Lab 2: Quick-run script for sensor agent demonstration.

This script demonstrates Lab 2 implementation with sensor-equipped agents.
"""

import sys
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

import logging
from src.core.environment import DisasterEnvironment
from src.agents.sensor_agent import SensorAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def run_lab2():
    """Run Lab 2 sensor agent demonstration."""
    logger.info("=" * 50)
    logger.info("Lab 2: Sensor Agent Implementation")
    logger.info("=" * 50)
    
    # Initialize environment
    environment = DisasterEnvironment()
    
    # Simulate disaster events
    environment.report_disaster("Downtown", "flood", 7)
    environment.report_disaster("Industrial Zone", "fire", 5)
    logger.info(f"Total disasters: {len(environment.get_active_disasters())}")
    
    # Initialize sensor agent
    agent = SensorAgent("sensor_monitor@localhost", "password")
    logger.info("Sensor agent initialized")
    
    # Agent perceives active disasters
    disasters = environment.get_active_disasters()
    for disaster in disasters:
        logger.info(f"Agent perceives: {disaster['type']} at {disaster['location']}")
    
    logger.info("Lab 2 demonstration complete")


if __name__ == "__main__":
    run_lab2()
