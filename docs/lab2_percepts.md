# Lab 2: Agent Percepts Explanation

## Overview

Agent percepts in this system represent the sensory inputs that agents receive from the disaster environment. These percepts allow agents to perceive and respond to disaster events.

## Percept Types

### 1. Disaster Percepts
Agents perceive disaster events occurring in the environment:
- **Location**: Geographic coordinates or area name
- **Type**: Classification of disaster (flood, earthquake, fire, etc.)
- **Severity**: Numerical scale (1-10) indicating disaster intensity
- **Timestamp**: When the disaster was detected

### 2. Environmental Percepts
Agents sense environmental conditions:
- **Temperature**: Current environmental temperature
- **Hazard Level**: Overall danger level in the area
- **Affected Population**: Estimated number of affected persons

## Agent Perception Cycle

1. **Sensing**: Agents periodically query the environment
2. **Processing**: Percepts are processed and analyzed
3. **Decision Making**: Agents make decisions based on percepts
4. **Action**: Agents perform response actions

## Implementation

Sensor agents implement percept handling through the `SensorBehaviour` class, which:
- Monitors environmental state
- Receives disaster event notifications
- Updates internal beliefs based on percepts
- Triggers appropriate response behaviors

## Example Scenario

```
Time: 10:00 AM
Percept: Flood disaster at Downtown (severity 7)
Action: Agent 1 initiates emergency evacuation
        Agent 2 requests additional resources
```

## Future Enhancements

- Hierarchical percept processing
- Multi-agent belief synchronization
- Temporal reasoning over percept sequences
