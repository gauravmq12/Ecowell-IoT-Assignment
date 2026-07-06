# Ecowell IoT Water Softener Simulator

## Problem Understanding

This project simulates an IoT-enabled Ecowell Water Softener system. The objective is to build a complete device simulator capable of generating real-time telemetry, processing remote commands, performing safety validations before regeneration, and visualizing the device status through a web dashboard.

The simulator mimics the behavior of an actual water softener by generating sensor values, maintaining operational states, logging events, and communicating with a backend server using REST APIs.

---

# System Architecture

```
                    +-------------------------+
                    |     React Dashboard     |
                    |     (Frontend UI)       |
                    +-----------+-------------+
                                |
                          HTTP Requests
                                |
                                ▼
                    +-------------------------+
                    |    Node.js Backend      |
                    |     Express Server      |
                    +-----------+-------------+
                                |
              -----------------------------------------
              |                                       |
         Telemetry API                          Command API
              |                                       |
              ▼                                       ▼
        Python Simulator  <----------------------------
              |
              |
       +------+------+
       |             |
   Sensors      State Machine
       |
 Safety Checker
       |
 Event Logger
```

---

# Tools and Components Used

## Frontend

- React
- Vite
- Axios
- React Icons

## Backend

- Node.js
- Express.js
- CORS

## Simulator

- Python
- Requests

---

# Project Structure

```
Ecowell-IoT-Assignment
│
├── backend
│   ├── server.js
│   └── package.json
│
├── dashboard
│   ├── src
│   │   ├── components
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   └── index.css
│   └── package.json
│
├── device
│   ├── simulator.py
│   ├── sensors.py
│   ├── state_machine.py
│   ├── telemetry.py
│   ├── safety.py
│   ├── events.py
│   ├── config.py
│   └── requirements.txt
│
└── README.md
```

---

# How to Run the Project

## 1. Backend

```bash
cd backend
npm install
node server.js
```

Runs on:

```
http://localhost:3000
```

---

## 2. Dashboard

```bash
cd dashboard
npm install
npm run dev
```

Runs on:

```
http://localhost:5173
```

---

## 3. Python Simulator

Create a virtual environment:

```bash
cd device
python -m venv venv
```

Activate it (Windows):

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the simulator:

```bash
python simulator.py
```

---

# API Endpoints Used

## Receive Telemetry

```
POST /telemetry
```

Used by the simulator to send live telemetry to the backend.

---

## Get Latest Device Status

```
GET /status
```

Used by the React dashboard to display the latest telemetry.

---

## Get Event Logs

```
GET /logs
```

Returns the latest device events.

---

## Send Regeneration Command

```
POST /command/regenerate
```

Queues a regeneration command.

---

## Get Pending Command

```
GET /command
```

Simulator polls this endpoint every second.

---

## Acknowledge Command

```
POST /command/ack
```

Clears the queued command after processing.

---

## Receive Events

```
POST /event
```

Stores simulator events in the backend.

---

# MQTT Topics or API Endpoints

This implementation uses REST APIs instead of MQTT.

Communication between the simulator and backend occurs through the following endpoints:

- POST /telemetry
- POST /event
- GET /command
- POST /command/ack

---

# Safety Checks Before Regeneration

Before regeneration begins, the simulator validates:

- Water pressure must be sufficient.
- Water flow must be available.
- Salt level must not be critically low.
- The device must be powered on.

If any safety condition fails, regeneration is blocked and an event is logged.

---

# Features Implemented

- Real-time telemetry simulation
- Water flow simulation
- Pressure simulation
- Salt consumption simulation
- TDS simulation
- Device state machine
- Remote regeneration command
- Safety validation
- Live dashboard
- Event logging with timestamps
- Automatic telemetry updates

---

# Known Limitations

- Telemetry is stored only in memory.
- No persistent database is used.
- REST API is used instead of MQTT.
- Sensor values are randomly generated.
- Single-device simulation only.
- No authentication for API endpoints.

---

# Future Improvements (V2)

- MQTT communication using a broker
- Database integration (MongoDB/PostgreSQL)
- Historical telemetry graphs
- Multi-device support
- User authentication and authorization
- Docker deployment
- Cloud deployment (AWS/Azure)
- Email/SMS alerts
- Device fault detection
- Mobile-responsive dashboard

---

# Created by

**Gaurav M**
