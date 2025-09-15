from agents.research_agent import ResearchAgent
from agents.qualify_agent import QualifyAgent
from agents.communication_agent import CommunicationAgent
from agents.reporting_agent import ReportingAgent
import textwrap
import json
import sys

def format_report_section(title, content, width=80):
    """Format a report section with title, wrapped content, and spacing."""
    print(f"## {title}")
    for paragraph in content.split("\n\n"):
        wrapped = textwrap.fill(paragraph, width=width)
        print(wrapped + "\n")

def save_report_md(report_data, filename="report_output.txt"):
    """Save the report in Markdown-style format."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# 🧠 Multi-Agent Report on {report_data['topic']}\n\n")
        f.write(f"## 🔍 Research Agent\n{report_data['research_agent']}\n\n")
        f.write(f"## ✅ Qualify Agent\n{report_data['qualify_agent']}\n\n")
        f.write(f"## 💬 Communication Agent\n{report_data['communication_agent']}\n\n")
        f.write(f"## 📊 Reporting Agent\n{report_data['reporting_agent']}\n\n")
        f.write("✨ End of Report ✨\n")

def run_workflow(topic: str):
    """Main multi-agent workflow, returns report data as dict."""

    # Initialize agents
    research_agent = ResearchAgent()
    qualify_agent = QualifyAgent()
    communication_agent = CommunicationAgent()
    reporting_agent = ReportingAgent()

    # Run workflow
    research_result = research_agent.run(topic)
    qualified_result = qualify_agent.run(research_result)
    communication_result = communication_agent.run(qualified_result)
    final_report = reporting_agent.run(communication_result)

    # Prepare report
    report_data = {
        "topic": topic,
        "research_agent": research_result,
        "qualify_agent": qualified_result,
        "communication_agent": communication_result,
        "reporting_agent": final_report,
    }

    # Save as file (for debugging / local use)
    save_report_md(report_data)

    return report_data

if __name__ == "__main__":
    # CLI mode OR MCP mode
    if len(sys.argv) > 1:
        # Called from MCP (Node server) with topic as argument
        topic = sys.argv[1]
        result = run_workflow(topic)
        print(json.dumps(result))   # ✅ return JSON to MCP
    else:
        # Run in CLI mode (manual testing)
        topic = input("Enter a topic for the report: ").strip()
        if not topic:
            print("⚠️ You must enter a valid topic.")
            exit(1)

        result = run_workflow(topic)

        # Print formatted report to console
        print("\n# 🧠 Multi-Agent Report\n")
        format_report_section("🔍 Research Agent", result["research_agent"])
        format_report_section("✅ Qualify Agent", result["qualify_agent"])
        format_report_section("💬 Communication Agent", result["communication_agent"])
        format_report_section("📊 Reporting Agent", result["reporting_agent"])
        print("✨ End of Report ✨\n")

        print("📂 Report saved to report_output.txt")
