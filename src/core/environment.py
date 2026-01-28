"""
Simulated Disaster Environment

This module defines the environment in which disaster response agents operate.
It manages disaster events, environmental state, and agent interactions.
"""

import logging
from datetime import datetime
from typing import Dict, List

logger = logging.getLogger(__name__)


class DisasterEnvironment:
    """
    Simulates a disaster environment for agent interaction.
    
    Manages disaster events, environmental hazards, and affected locations.
    """
    
    def __init__(self):
        """Initialize the disaster environment."""
        self.disasters: List[Dict] = []
        self.locations: Dict = {}
        self.timestamp = datetime.now()
        logger.info("Disaster Environment initialized")
    
    def report_disaster(self, location: str, disaster_type: str, severity: int):
        """
        Report a new disaster event.
        
        Args:
            location: Geographic location of the disaster
            disaster_type: Type of disaster (flood, earthquake, etc.)
            severity: Severity level (1-10)
        """
        event = {
            'timestamp': datetime.now(),
            'location': location,
            'type': disaster_type,
            'severity': severity
        }
        self.disasters.append(event)
        logger.info(f"Disaster reported: {disaster_type} at {location} (severity: {severity})")
    
    def get_active_disasters(self) -> List[Dict]:
        """Get list of active disasters."""
        return self.disasters
