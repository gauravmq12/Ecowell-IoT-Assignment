import "./StatusCard.css";

function StatusCard({ title, value, unit, icon }) {
  return (
    <div className="status-card">
      <div className="status-icon">{icon}</div>

      <h3>{title}</h3>

      <h2>
        {value} {unit}
      </h2>
    </div>
  );
}

export default StatusCard;