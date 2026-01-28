"""
Lab 1: Basic Agent Implementation

This module implements the basic disaster response agent with fundamental behaviors.
"""

import logging
from spade.agent import Agent
from spade.behaviour import CyclicBehaviour

logger = logging.getLogger(__name__)


class BasicBehaviour(CyclicBehaviour):
    """Basic cyclic behavior for the disaster response agent."""
    
    async def run(self):
        """Execute the basic agent behavior."""
        logger.info(f"{self.agent.name} performing basic disaster response")


class BasicAgent(Agent):
    """
    Basic disaster response agent.
    
    Lab 1 implementation demonstrating fundamental agent creation and behavior.
    """
    
    async def setup(self):
        """Set up the basic agent with default behavior."""
        logger.info(f"Setting up {self.name}")
        
        # Add basic behavior
        behaviour = BasicBehaviour()
        self.add_behaviour(behaviour)
