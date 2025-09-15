# 🤝 Multi-Agent System (React + Node + Python)

This project is an **integrated multi-agent system** that combines a **React frontend**, a **Node.js server**, and **Python-based agents**.  
It demonstrates how different agents (Research, Qualify, Communication, and Reporting) collaborate to generate reports on any given topic.

---

## 🚀 Features
- 🖥 **Frontend (React):** Clean UI for entering topics and viewing agent outputs.
- 🌐 **Backend (Node.js):** Acts as the middle layer (MCP server) to connect frontend with Python.
- 🐍 **Python Agents:** Each agent has a specific responsibility:
  - 🔍 Research Agent – collects information.
  - ✅ Qualify Agent – evaluates findings.
  - 💬 Communication Agent – structures responses.
  - 📊 Reporting Agent – generates final reports.

---



---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repo
```bash
git clone https://github.com/Joyal2/react-node-python-agents.git
cd react-node-python-agents


cd node_server
npm install
node server.js



cd ../frontend
npm install
npm start


cd ../python_agents
python main.py


🛠 Tech Stack

React (Frontend)

Node.js + Express (Middleware server)

Python (Agents)

TailwindCSS + React Markdown (UI styling & rendering)



---

👉 Next step:  
Save this as `README.md` in the **root folder** (`multi_agent_system/`) and push it:

```bash
git add README.md
git commit -m "Added README"
git push origin main
