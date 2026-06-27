# Relic Ring Protocol 🚀

## Launch26 Hackathon - Phase 01 Submission

Relic Ring Protocol is a resilient interplanetary communication network simulator built for the **Launch26 Hackathon - Phase 01** challenge.

The system simulates communication between planets in the Zeta-26 universe by:

* Dynamically loading the universe configuration
* Generating communication towers
* Building an interplanetary communication graph
* Computing lowest-latency routes
* Translating messages across planetary codices
* Simulating packet transmissions
* Handling network failures through automatic rerouting

---

# 🌌 Features

## ✅ Dynamic Universe Initialization

* Loads universe information from a JSON configuration file.
* Supports easy expansion by modifying configuration files without changing source code.

---

## ✅ Communication Tower Generation

Each planet automatically generates communication towers based on:

* Planet radius
* Number of active towers

Towers are positioned evenly around the planet.

---

## ✅ Network Graph Construction

The communication network is represented as a graph using **NetworkX**.

Graph properties include:

* Nodes → Planets
* Edges → Communication links
* Edge weights → Latency

---

## ✅ Lowest-Latency Routing

Uses **Dijkstra's Algorithm** to determine the optimal communication route between two planets.

Routing is based on:

* Internal planetary transit latency
* Interplanetary travel latency
* Tower processing delays

---

## ✅ Multi-Hop Packet Transmission

Simulates packet transmission across multiple planets.

At each hop the system:

1. Encodes the payload using the destination planet's codex.
2. Converts payload to binary.
3. Decodes the payload.
4. Records transmission metadata.

---

## ✅ Dynamic Codex Translation

Each planet uses a unique numeral base (codex).

Example:

| Planet  | Codex Base |
| ------- | ---------- |
| Aegis   | 4          |
| Boreas  | 5          |
| Dawn    | 6          |
| Elysium | 11         |
| Fenix   | 9          |
| Caelum  | 14         |

Messages are automatically translated at every hop.

---

## ✅ Hop Logging

Every transmission stores detailed hop information.

Example:

```python
{
    'source_planet': 'Boreas',
    'destination_planet': 'Dawn',
    'sender_tower': 1,
    'receiver_tower': 5
}
```

---

## ✅ Dynamic Failure Recovery (Chaos Test)

The system supports:

* Node failures
* Automatic rerouting
* Packet delivery after failures

Example:

Initial route:

```text
Boreas → Dawn → Caelum
```

After Dawn failure:

```text
Boreas → Elysium → Caelum
```

---

## ✅ Interactive Web Dashboard

Users can dynamically interact with:

* Source and destination planet selection
* Message payload input
* Network visualization with graph display
* Real-time transmission tracking
* Chaos testing and failure simulation
* Statistics and route comparison
* Event logging and monitoring

No hardcoded routes are used.

---

# 🏗️ Project Structure

```text
launch-26-phase-1/
│
├── config/
│   └── universe-config.json
│
├── models/
│   ├── packet.py
│   ├── planet.py
│   ├── tower.py
│   └── universe.py
│
├── services/
│   ├── codex_service.py
│   ├── config_loader.py
│   ├── graph_service.py
│   ├── input_service.py
│   ├── latency_service.py
│   ├── routing_service.py
│   ├── tower_routing_service.py
│   └── tower_service.py
│
├── simulator/
│   └── transmission_simulator.py
│
├── visualization/
│   ├── packet_animation.py
│   └── universe_visualizer.py
│
├── dashboard/
│   ├── __init__.py
│   ├── chaos_panel.py
│   ├── comparison_panel.py
│   ├── config.py
│   ├── controls.py
│   ├── event_log.py
│   ├── graph_converter.py
│   ├── graph_plotly.py
│   ├── layout.py
│   ├── packet_panel.py
│   ├── route_panel.py
│   ├── statistics_panel.py
│   ├── transmission_adapter.py
│   └── transmission_panel.py
│
├── output/
│
├── main.py
├── app.py
├── Dockerfile
├── docker-compose.yml
├── environment.yml
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Environment Setup

## 1. Clone Repository

```bash
git clone <repository-url>
cd launch-26-phase-1
```

---

## 2. Create Conda Environment

```bash
conda env create -f environment.yml
```

---

## 3. Activate Environment

```bash
conda activate relic-ring
```

---

# ▶️ Running the Project

## Option 1: CLI Interface

Execute:

```bash
python main.py
```

## Option 2: Web Dashboard

Execute:

```bash
python app.py
```

Then open your browser to `http://localhost:8050`

## Option 3: Docker

```bash
docker-compose up
```

---

# 🖥️ Example Execution (CLI)

```text
Available Planets

1. Aegis
2. Boreas
3. Dawn
4. Elysium
5. Fenix
6. Caelum

Select Origin Planet: 2
Select Destination Planet: 6

Enter Message to Send: Hello Launch26
```

---

# 🔁 Routing Example

```text
Best Route:

Boreas -> Dawn -> Caelum
```

---

# 📦 Packet Transmission Example

```text
Boreas -> Dawn

Encoded (Base 6):
['321', '52']

Binary Stream:
1100100001 01010010

Decoded Message:
Hello Launch26
```

---

# ⚠️ Chaos Test Example

```text
Original Route

Boreas -> Dawn -> Caelum

Node 'Dawn' has been disabled.

Recomputing route...

New Route

Boreas -> Elysium -> Caelum
```

---

# 🧠 Algorithms Used

## Dijkstra's Algorithm

Used for:

* Lowest-latency route computation
* Dynamic rerouting

---

## Tower Pair Optimization

Determines:

* Closest sender tower
* Closest receiver tower

for every interplanetary transmission.

---

# 📊 Latency Model

Total latency consists of:

```text
Total Latency =
Source Internal Transit
+ Interplanetary Void Travel
+ Destination Internal Transit
```

### Internal Transit

Includes:

* Fiber traversal time
* Tower processing delays

### Void Transit

Includes:

* Atmospheric refraction
* Interplanetary distance
* Speed of light constraints

---

# 🎥 Demo Workflow

1. Load universe.
2. Visualize network.
3. Select source and destination planets.
4. Compute lowest-latency route.
5. Simulate packet transmission.
6. Display codex transformations.
7. Perform chaos test.
8. Demonstrate automatic rerouting.
9. Deliver packet successfully after failure.

---

# 🛠️ Technologies Used

* Python 3.12
* NetworkX
* Matplotlib
* Plotly
* Pydantic
* NumPy
* Dash
* Conda
* Docker

---

# 🏆 Launch26 Challenge Requirements Covered

| Requirement              | Status |
| ------------------------ | ------ |
| Dynamic universe loading | ✅      |
| Lowest latency routing   | ✅      |
| Multi-hop communication  | ✅      |
| Codex translation        | ✅      |
| Packet tracing           | ✅      |
| Hop logging              | ✅      |
| Dynamic rerouting        | ✅      |
| Chaos testing            | ✅      |
| Visualization            | ✅      |
| Web Dashboard            | ✅      |

---

# 👥 Team

**Team Name:** Syndicate

Built for **Launch26 Hackathon - Phase 01** 🚀
