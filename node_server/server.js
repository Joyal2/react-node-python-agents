// server.js
const express = require("express");
const bodyParser = require("body-parser");
const cors = require("cors");
const { spawn } = require("child_process");
const path = require("path");

const app = express();
const PORT = 5000;

app.use(cors());
app.use(bodyParser.json());

// ✅ Run Python workflow
app.post("/run", (req, res) => {
  const userInput = req.body.topic; // <-- fixed (frontend sends topic)
  console.log("🚀 Running Python script with input:", userInput);

  const pythonPath = "python"; // or "python3" if needed
  const scriptPath = path.join(
    __dirname,
    "../python_agents/run_workflow.py"
  );

  const py = spawn(pythonPath, [scriptPath, userInput]);

  let output = "";
  let errorOutput = "";

  py.stdout.on("data", (data) => {
    output += data.toString();
  });

  py.stderr.on("data", (data) => {
    errorOutput += data.toString();
  });

  py.on("close", (code) => {
    if (code !== 0) {
      console.error(`❌ Python exited with error code: ${code}`);
      console.error(`Python error: ${errorOutput}`);
      return res.status(500).json({ error: errorOutput });
    }

    try {
      // ✅ Ensure Python returns JSON
      const result = JSON.parse(output);
      res.json(result);
    } catch (err) {
      console.error("❌ Failed to parse Python output:", output);
      res.status(500).json({ error: "Invalid JSON from Python" });
    }
  });
});

app.listen(PORT, () => {
  console.log(`🚀 Server running at http://localhost:${PORT}`);
});
