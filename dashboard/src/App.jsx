import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";
import {
  FaTint,
  FaWater,
  FaBolt,
  FaChartLine,
  FaCogs,
  FaFlask
} from "react-icons/fa";

import StatusCard from "./components/StatusCard";

function App() {
  const [device, setDevice] = useState({});
  const [logs, setLogs] = useState([]);

  const fetchStatus = async () => {
    try {
      const res = await axios.get("http://localhost:3000/status");
      setDevice(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchLogs = async () => {
  try {
    const res = await axios.get("http://localhost:3000/logs");
    setLogs(res.data);
  } catch (err) {
    console.error(err);
  }
};

  useEffect(() => {
    fetchStatus();
  fetchLogs();

  const interval = setInterval(() => {
    fetchStatus();
    fetchLogs();
  }, 1000);

  return () => clearInterval(interval);
}, []);

  const startRegeneration = async () => {
    try {
      await axios.post("http://localhost:3000/command/regenerate");
      alert("Regeneration command sent!");
    } catch (err) {
      console.error(err);
    }
  };

 return (
  <div className="container">
    <h1>Ecowell IoT Dashboard</h1>

    <div className="card">

      <div className="grid">

        <StatusCard
          title="State"
          value={device.state}
          icon={<FaCogs />}
        />

        <StatusCard
          title="Flow"
          value={device.flow}
          unit="L/min"
          icon={<FaTint />}
        />

        <StatusCard
          title="Pressure"
          value={device.pressure}
          unit="bar"
          icon={<FaChartLine />}
        />

        <StatusCard
          title="Salt"
          value={device.salt}
          unit="%"
          icon={<FaFlask />}
        />

        <StatusCard
          title="TDS"
          value={device.tds}
          unit="ppm"
          icon={<FaWater />}
        />

        <StatusCard
          title="Power"
          value={device.power ? "ON" : "OFF"}
          icon={<FaBolt />}
        />

      </div>

      <div className="event-log">

  <h2>📋 Event Log</h2>

  {logs.length === 0 ? (
    <p>No events yet.</p>
  ) : (
    logs.map((log, index) => (
      <div key={index} className="log-item">
        <strong>{log.timestamp}</strong> - {log.event}
      </div>
    ))
  )}

</div>

<button onClick={startRegeneration}>
  Start Regeneration
</button>

    </div>
  </div>
);
}

export default App;