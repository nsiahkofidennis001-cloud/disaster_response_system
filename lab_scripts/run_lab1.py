"""
Lab 1: Quick-run script for basic agent demonstration.

This script demonstrates Lab 1 implementation with basic agents.
"""

import sys
import os
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

import logging
from src.core.environment import DisasterEnvironment
from src.agents.basic_agent import BasicAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def run_lab1():
    """Run Lab 1 basic agent demonstration."""
    logger.info("=" * 50)
    logger.info("Lab 1: Basic Agent Implementation")
    logger.info("=" * 50)
    
    # Initialize environment
    environment = DisasterEnvironment()
    logger.info("Environment setup complete")
    
    # Initialize basic agent
    agent = BasicAgent("basic_responder@localhost", "password")
    logger.info("Basic agent initialized")
    
    logger.info("Lab 1 demonstration complete")


if __name__ == "__main__":
    run_lab1()
