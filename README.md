# Apache Pulsar Playground 🚀

A local laboratory for experimenting with Apache Pulsar, modeled after a high-performance event-streaming environment. This playground provides a complete setup including the Pulsar Broker, Pulsar Manager UI, and Python-based examples for Producers and Consumers.

## 🏗️ Architecture

- **Apache Pulsar**: Standalone mode (Broker, BookKeeper, ZooKeeper).
- **Pulsar Manager**: Web-based GUI for cluster management.
- **PostgreSQL**: Backend storage for Pulsar Manager metadata.
- **Python SDK**: For application-level interaction.

## 📂 Project Structure

```text
pulsar-playground/
├── Makefile               # Task automation (up, down, produce, consume)
├── docker-compose.yml     # Infrastructure orchestration
├── setup.sh               # Environment initialization script
├── requirements.txt       # Python dependencies
├── app/
│   ├── producer.py        # Example message producer
│   └── consumer.py        # Example message consumer
└── scripts/
    └── create_topics.py   # Admin script for Tenants/Namespaces/Topics
```

## 🛠️ Getting Started

### 1. Prerequisites
- [Docker](https://www.docker.com/) and Docker Compose.
- Python 3.9+.

### 2. Quick Setup
Initialize the environment, install dependencies, and start the cluster:
```bash
make setup
```

### 3. Run the Playground
Open two terminal windows to see the real-time event streaming:

**Terminal 1 (Consumer):**
```bash
make consume
```

**Terminal 2 (Producer):**
```bash
make produce
```

## 🖥️ Pulsar Manager (UI)

Monitor your topics, subscriptions, and message rates via the dashboard:

1.  **URL**: [http://localhost:9527](http://localhost:9527)
2.  **Login**:
    - **User**: `admin`
    - **Password**: `password`
3.  **Add Environment**:
    - **Environment Name**: `dev-cluster`
    - **Service URL**: `http://pulsar:8080`

## ⚙️ Makefile Commands

| Command | Description |
| :--- | :--- |
| `make setup` | Install pip requirements and initialize the Pulsar cluster. |
| `make up` | Start the Docker containers. |
| `make down` | Stop the Docker containers. |
| `make produce` | Run the Python producer script. |
| `make consume` | Run the Python consumer script. |
| `make clean` | Remove all containers and volumes (Wipe data). |

## 🧪 Key Concepts Demonstrated
- **Multi-tenancy**: Uses `my-tenant/my-namespace` hierarchy.
- **Shared Subscriptions**: The consumer is configured as `Shared`, allowing for horizontal scaling.
- **Explicit Acknowledgement**: Demonstrates the `consumer.acknowledge(msg)` pattern.
- **Partitioned Topics**: The setup script creates a topic with 3 partitions by default.

---


