import React from "react";
import "../styles/detailsPanel.css";

const GraphDetailsPanel = ({ node, edges, onClose }) => {
  if (!node) {
    return (
      <div className="details-panel empty">
        <h3>No Selection</h3>
        <p>Click a node to view its relationships.</p>
      </div>
    );
  }

  const incoming = edges.filter((e) => e.target === node.id);
  const outgoing = edges.filter((e) => e.source === node.id);

  return (
    <div className="details-panel">
      <div className="panel-header">
        <h2>{node.data.label}</h2>
        <button className="close-btn" onClick={onClose}>✕</button>
      </div>

      <div className="meta">
        <span className="tag">{node.data.rawType}</span>
      </div>

      <div className="section">
        <h4>Outgoing</h4>
        {outgoing.map((e) => (
          <div key={e.id}>➝ {e.label}</div>
        ))}
      </div>

      <div className="section">
        <h4>Incoming</h4>
        {incoming.map((e) => (
          <div key={e.id}>← {e.label}</div>
        ))}
      </div>
    </div>
  );
};

export default GraphDetailsPanel;


