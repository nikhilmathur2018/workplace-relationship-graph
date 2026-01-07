import React, { useEffect, useState } from "react";
import ReactFlow, { Background, Controls, MiniMap } from "reactflow";
import "reactflow/dist/style.css";
import dagre from "dagre";

import GraphDetailsPanel from "./GraphDetailsPanel";
import "../styles/graph.css";

const NODE_WIDTH = 200;
const NODE_HEIGHT = 60;

const typeColors = {
  organization: "#D1FAE5",
  team: "#BFDBFE",
  employee: "#FEF3C7",
  task: "#FDE68A",
  module: "#FECACA",
  project: "#FECACA",
  system: "#E0E7FF",
};

const dagreGraph = new dagre.graphlib.Graph();
dagreGraph.setDefaultEdgeLabel(() => ({}));

const layoutGraph = (nodes, edges) => {
  if (!nodes.length) return [];

  dagreGraph.setGraph({ rankdir: "TB", nodesep: 60, ranksep: 100 });

  nodes.forEach((n) => {
    dagreGraph.setNode(n.id, { width: NODE_WIDTH, height: NODE_HEIGHT });
  });

  edges.forEach((e) => dagreGraph.setEdge(e.source, e.target));

  dagre.layout(dagreGraph);

  return nodes.map((n) => {
    const pos = dagreGraph.node(n.id);
    return {
      ...n,
      position: {
        x: pos.x - NODE_WIDTH / 2,
        y: pos.y - NODE_HEIGHT / 2,
      },
    };
  });
};

const normalizeLabel = (label, type) => {
  if (!label) return "";
  if (label.includes("(")) return label;
  if (type === "employee") return `${label} (Employee)`;
  return label;
};

const filterUnusedNodes = (nodes, relationships) => {
  const used = new Set();
  relationships.forEach((r) => {
    used.add(String(r.from));
    used.add(String(r.to));
  });
  return nodes.filter((n) => used.has(String(n.id)));
};

const GraphView = () => {
  const [nodes, setNodes] = useState([]);
  const [edges, setEdges] = useState([]);
  const [selectedNode, setSelectedNode] = useState(null);

  useEffect(() => {
    loadGraph();
  }, []);

  const loadGraph = async () => {
    const res = await fetch("http://127.0.0.1:8000/api/graph/visualize/");
    const data = await res.json();

    const cleanedNodes = filterUnusedNodes(
      data.nodes,
      data.relationships
    );

    const rfNodes = cleanedNodes.map((n) => ({
      id: String(n.id),
      data: { label: normalizeLabel(n.label, n.type), type: n.type },
      position: { x: 0, y: 0 },
      style: {
        background: typeColors[n.type] || "#F3F4F6",
        border: "1px solid #9CA3AF",
        borderRadius: 10,
        padding: 12,
        width: NODE_WIDTH,
        fontWeight: 600,
        fontSize: 13,
        textAlign: "center",
      },
    }));

    const rfEdges = data.relationships.map((r, i) => ({
      id: `e-${i}`,
      source: String(r.from),
      target: String(r.to),
      label: r.relation || "",
      type: "step",
      animated: true,
      markerEnd: { type: "arrowclosed" },
    }));

    setEdges(rfEdges);
    setNodes(layoutGraph(rfNodes, rfEdges));
  };

  return (
    <div className="graph-layout">
      {/* LEFT SIDE: HEADER + GRAPH */}
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          flex: 1,
          minWidth: 0,
        }}
      >
        {/* Header */}
        <div
          style={{
            padding: "14px 20px",
            borderBottom: "1px solid #1F2937",
            background: "#0F172A",
          }}
        >
          <h2 style={{ margin: 0, color: "#F9FAFB", fontSize: 20 }}>
            Workplace Relationship Graph
          </h2>
          <p style={{ margin: "6px 0 0", color: "#CBD5E1", fontSize: 13 }}>
            The Project describes the overall purpose of the graph — a visual
            representation of workplace relationships across people, teams,
            systems, and services.
          </p>
        </div>

        {/* Graph */}
        <div className="graph-container" style={{ flex: 1 }}>
          <ReactFlow
            nodes={nodes}
            edges={edges}
            fitView
            onNodeClick={(_, node) => setSelectedNode(node)}
          >
            <Background gap={24} />
            <MiniMap nodeColor={(n) => typeColors[n.data?.type]} />
            <Controls />
          </ReactFlow>
        </div>
      </div>

      {/* RIGHT SIDE PANEL */}
      <GraphDetailsPanel
        node={selectedNode}
        edges={edges}
        onClose={() => setSelectedNode(null)}
      />
    </div>
  );
};

export default GraphView;


