"""
Lab 2: Sensor Agent Implementation

This module implements the sensor-equipped disaster response agent with environmental perception.
"""

import logging
from spade.agent import Agent
from spade.behaviour import CyclicBehaviour

logger = logging.getLogger(__name__)


class SensorBehaviour(CyclicBehaviour):
    """Sensor-based cyclic behavior for the disaster response agent."""
    
    async def run(self):
        """Execute sensor readings and environmental perception."""
        logger.info(f"{self.agent.name} reading environmental sensors")


class SensorAgent(Agent):
    """
    Sensor-equipped disaster response agent.
    
    Lab 2 implementation with environmental perception capabilities.
    Agents can sense disaster events and respond accordingly.
    """
    
    async def setup(self):
        """Set up the sensor agent with perception behavior."""
        logger.info(f"Setting up {self.name}")
        
        # Add sensor behavior
        behaviour = SensorBehaviour()
        self.add_behaviour(behaviour)
