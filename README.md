# Relic Ring Protocol

A network simulation system developed for the **Launch26 Hackathon** to reconstruct interplanetary communication across the **Zeta-26** star system.

The system simulates physical signal propagation, codex translation between planets, shortest-path routing, and dynamic rerouting under node failures.

---

## Features

* Dynamic parsing of `universe-config.json`
* Interplanetary network graph construction
* Physical latency simulation

  * Fiber transit delay
  * Tower processing delay
  * Atmospheric refraction delay
  * Void transmission delay
* Codex (numerical base) translation between planets
* Lowest-latency route computation
* Multi-hop packet transmission
* Dynamic rerouting around failed nodes or links
* Packet hop logging and visualization

---

## Project Structure

```text
launch-26-phase-1/
│
├── config/
│   └── universe-config.json      # Universe setup
│
├── dashboard/                     # Streamlit dashboard pages & components
│   ├── graph_plotly.py
│   ├── controls.py
│   ├── transmission_panel.py
│   └── ...
│
├── models/                        # Core domain models
│   ├── packet.py
│   ├── planet.py
│   └── ...
│
├── services/                      # Business logic & latency/codex calculations
│   ├── latency_service.py
│   ├── codex_service.py
│   └── ...
│
├── simulator/                     # Simulation execution engine
│   └── transmission_simulator.py
│
├── visualization/                 # CLI-based visualizations (network graphs)
│   └── universe_visualizer.py
│
├── app.py                         # Streamlit UI Entry Point
├── main.py                        # Interactive CLI Entry Point
├── Dockerfile                     # Docker container configuration
├── docker-compose.yml             # Docker Compose orchestration
├── requirements.txt               # PIP dependencies (for Docker)
├── environment.yml                # Conda environment definition
├── README.md                      # Documentation
└── .gitignore
```

---

## Prerequisites

For the easiest setup, install **Docker** and **Docker Compose**:
* [Docker Desktop (Windows/macOS/Linux)](https://www.docker.com/products/docker-desktop/)

Alternatively, for local machine installation, install a Conda distribution:
* [Miniconda](https://docs.anaconda.com/miniconda/) or [Anaconda](https://www.anaconda.com/download/)

---

## Environment Setup & Running

### Option 1: Running with Docker (Recommended)

Docker Compose allows you to spin up the Streamlit UI or run the interactive CLI immediately without installing Python or packages locally.

#### 1. Clone the repository
```bash
git clone <your-github-repository-url>
cd relic-ring-protocol
```

#### 2. Run the Interactive Streamlit Web UI
Build and start the web dashboard service:
```bash
docker compose up relic-ring-dashboard
```
Once the container starts, open your web browser and navigate to:
**[http://localhost:8501](http://localhost:8501)** to interact with the dashboard.

#### 3. Run the Interactive CLI Application
If you want to run the terminal-based simulator instead:
```bash
docker compose run --rm relic-ring-protocol
```

---

### Option 2: Running with Local Conda Environment

If you prefer to run the application natively on your host machine:

#### 1. Create the Conda environment
```bash
conda env create -f environment.yml
```

#### 2. Activate the environment
```bash
conda activate relic-ring
```

#### 3. Run the CLI Application
```bash
python main.py
```

#### 4. Run the Streamlit Dashboard Application
Ensure you have `streamlit` and `plotly` installed:
```bash
pip install streamlit plotly
streamlit run app.py
```


---

## Configuration

The universe configuration is stored in:

```text
config/universe-config.json
```

All planetary properties and physical constants
are loaded dynamically from this file.

No planetary values are hardcoded.

---

## Core Simulation Components

### Physical Propagation

The protocol calculates latency using:

* Internal crust fiber transit
* Tower processing delays
* Atmospheric refraction
* Interplanetary void transmission

### Routing

* Enforces maximum wireless hop distance.
* Computes the lowest-latency route.
* Supports dynamic rerouting around failed nodes.

### Data Translation

Messages are translated between planetary codices during transmission.

Example:

```text
ASCII → Next Hop Codex → Binary Stream
```

---

## Demonstration Milestones

The implementation demonstrates:

* Universe initialization
* Multi-hop packet transmission
* Detailed latency breakdown
* Dynamic rerouting under failures

---

## Team

Launch26

Syndicate Team 

University of Kelaniya
