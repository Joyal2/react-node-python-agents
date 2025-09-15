const express = require("express");
const { spawn } = require("child_process");
const router = express.Router();

// POST /api/mcp/run
router.post("/run", (req, res) => {
  const { topic } = req.body;

  const python = spawn("python", ["python_agents/run_workflow.py", topic]);

  let result = "";
  python.stdout.on("data", (data) => {
    result += data.toString();
  });

  python.stderr.on("data", (data) => {
    console.error(`❌ Python error: ${data}`);
  });

  python.on("close", () => {
    res.json({ output: result.trim() });
  });
});

module.exports = router;
