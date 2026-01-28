# Disaster Response System

A multi-agent system for simulating disaster response scenarios using the SPADE (Smart Python Agent Development Environment) framework.

## Project Overview

This project implements agent-based models for disaster response coordination. It includes basic agents for Lab 1 and sensor-equipped agents for Lab 2, demonstrating agent communication and environmental perception.

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd disaster_response_system
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure

- **src/**: Main source code
  - `main.py`: Entry point for the system
  - `agents/`: Agent implementations
  - `core/`: Environment and shared utilities
- **docs/**: Laboratory reports and documentation
- **logs/**: Execution logs and event logs
- **lab_scripts/**: Quick-run scripts for lab demonstrations

## Running the System

### Lab 1 (Basic Agent)
```bash
python lab_scripts/run_lab1.py
```

### Lab 2 (Sensor Agent)
```bash
python lab_scripts/run_lab2.py
```

### Full System
```bash
python src/main.py
```

## Documentation

- [Lab 1 Report](docs/lab1_report.pdf): Environment setup and basic agent implementation
- [Lab 2 Percepts](docs/lab2_percepts.md): Agent perception explanation

## License

This project is part of a laboratory course.