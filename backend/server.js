const express = require("express");
const cors = require("cors");

const app = express();

app.use(cors());
app.use(express.json());

const PORT = 3000;

// Store latest telemetry in memory
let latestTelemetry = {};

// Store event history
let logs = [];
let pendingCommand = null;

// Health check
app.get("/", (req, res) => {
  res.send("Ecowell IoT Backend Running");
});

// Receive telemetry from simulator
app.post("/telemetry", (req, res) => {
  latestTelemetry = req.body;

  console.log("Telemetry Received:");
  console.log(latestTelemetry);

  res.json({
    success: true,
  });
});

// Return latest telemetry
app.get("/status", (req, res) => {
  res.json(latestTelemetry);
});

// Return logs
app.get("/logs", (req, res) => {
  res.json(logs);
});

// Queue a regeneration command
app.post("/command/regenerate", (req, res) => {
  pendingCommand = "START_REGENERATION";

  console.log("Regeneration command queued.");

  res.json({
    success: true,
    command: pendingCommand,
  });
});

// Device checks for pending command
app.get("/command", (req, res) => {
  res.json({
    command: pendingCommand,
  });
});

// Device acknowledges command
app.post("/command/ack", (req, res) => {
  pendingCommand = null;

  res.json({
    success: true,
  });
});

// Receive events from simulator
app.post("/event", (req, res) => {
  const { event } = req.body;

  logs.unshift({
    timestamp: new Date().toLocaleTimeString(),
    event: event,
  });

  // Keep only the latest 50 events
  if (logs.length > 50) {
    logs.pop();
  }

  res.json({
    success: true,
  });
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
