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
relic-ring-protocol/
│
├── config/
│   └── universe-config.json
│
├── models/
├── services/
├── simulator/
├── visualization/
├── tests/
├── docs/
│
├── main.py
├── environment.yml
├── README.md
└── .gitignore
```

---

## Prerequisites

Install one of the following:

* Anaconda
* Miniconda

---

## Environment Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd relic-ring-protocol
```

### 2. Create the Conda environment

```bash
conda env create -f environment.yml
```

### 3. Activate the environment

```bash
conda activate relic-ring
```

### 4. Verify installation

```bash
python --version
```

Expected output:

```text
Python 3.11.x
```

---

## Running the Application

Run the application using:

```bash
python main.py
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
