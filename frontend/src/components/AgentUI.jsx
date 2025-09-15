import { useState } from "react";

function AgentUI() {
  const [topic, setTopic] = useState("");
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setLoading(true);
    try {
      const response = await fetch("http://localhost:5000/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic }), // ✅ fixed
      });
      const data = await response.json();
      setReport(data); // ✅ store JSON response
    } catch (err) {
      console.error(err);
      alert("Error running agents!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-4">
      <h1>🧑‍🤝‍🧑 Multi-Agent Report Generator</h1>
      <input
        type="text"
        placeholder="Enter topic"
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
      />
      <button onClick={handleSubmit} disabled={loading}>
        {loading ? "Running..." : "Generate Report"}
      </button>

      {report && (
        <div className="report-box">
          <h2>📄 Final Report on {report.topic}</h2>

          <h3>🔍 Research Agent</h3>
          <pre>{report.research_agent}</pre>

          <h3>✅ Qualify Agent</h3>
          <pre>{report.qualify_agent}</pre>

          <h3>💬 Communication Agent</h3>
          <pre>{report.communication_agent}</pre>

          <h3>📊 Reporting Agent</h3>
          <pre>{report.reporting_agent}</pre>
        </div>
      )}
    </div>
  );
}

export default AgentUI;
