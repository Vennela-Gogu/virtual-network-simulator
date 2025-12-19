Virtual Network Simulator for Packet Tracing

*Overview

This project is an API-driven Virtual Network Simulator that models the journey of a network packet through a configurable virtual network.
It simulates DNS resolution, IP routing, firewall rule enforcement, and TTL (Time-To-Live) behavior, producing a detailed hop-by-hop trace of the packet’s path.

The simulator is designed to help understand core networking concepts in a controlled, rule-based environment.


---
*Features

DNS resolution (A and CNAME records)

Longest Prefix Match routing

Firewall rule evaluation (allow/deny)

TTL decrement and expiration handling

Clear error reporting (NXDOMAIN, No route to host, TTL exceeded)

REST API built using FastAPI



---

*Tech Stack

Python

FastAPI

Uvicorn

JSON-based configuration

In-memory data structures



---

*Project Structure

virtual-network-simulator/
│
├── app/
│   ├── main.py
│   ├── dns_resolver.py
│   ├── routing_engine.py
│   ├── firewall.py
│
├── config/
│   ├── scenario-basic.json
│   ├── scenario-complex.json
│
├── requirements.txt
├── README.md


---
*Setup Instructions

1️⃣ Clone the Repository

git clone <https://github.com/Vennela-Gogu/virtual-network-simulator.git>
cd virtual-network-simulator

2️⃣ Create Virtual Environment (Optional but Recommended)

python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux/Mac

3️⃣ Install Dependencies

pip install -r requirements.txt

4️⃣ Run the Application

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000

Swagger UI:

http://127.0.0.1:8000/docs

---

*API Documentation

POST /trace

Simulates the journey of a network packet and returns a step-by-step trace.

Request JSON Example

{
  "source_ip": "10.0.0.2",
  "destination": "example.com",
  "protocol": "TCP",
  "destination_port": 80,
  "ttl": 4
}

Successful Response Example

[
  {
    "location": "DNS Resolver",
    "action": "Resolved example.com to 192.168.1.10"
  },
  {
    "location": "Router",
    "action": "Forwarded to 10.0.0.1 via eth0"
  },
  {
    "location": "Firewall",
    "action": "Allowed by rule #1"
  }
]


---

❌ Failed Trace Example (Firewall Blocked)

[
  {
    "location": "DNS Resolver",
    "action": "Resolved example.com to 192.168.1.10"
  },
  {
    "location": "Router",
    "action": "Forwarded to 10.0.0.1 via eth0"
  },
  {
    "location": "Firewall",
    "action": "Blocked by rule #3"
  }
]


---

*Configuration Files

config/scenario-basic.json

Demonstrates:

DNS resolution

Basic routing

Successful packet delivery


config/scenario-complex.json

Demonstrates:

Firewall blocking

TTL expiry

No route to host scenarios


These configuration files are loaded at application startup and used by the simulator to model the network.

---
*Demonstration

Annotated screenshots demonstrate:

Successful packet trace

Firewall-blocked packet trace

---

