# 🤖 Autonomous Web Research Agent (Agentic AI)

## 📌 Overview

This project is a **Dockerized, multi-agent autonomous research system** built using **CrewAI**. It demonstrates how multiple AI agents (Planner, Researcher, Writer) can collaboratively break down a topic, perform structured research, and generate a high-quality research report **without human intervention**.

The system is designed to showcase **Agentic AI concepts**, including task decomposition, role-based agents, sequential orchestration, and LLM-powered reasoning.

---

## 🧠 Why This Project Matters

Most AI projects stop at single-prompt LLM usage. This project goes further by:

* Using **multiple specialized agents**
* Enabling **inter-agent collaboration**
* Running inside **Docker (production-style setup)**
* Producing **structured, long-form research output**

This makes it highly relevant for roles in:

* AI / ML Engineering
* Data Engineering
* Applied GenAI / Agentic AI
* Research Automation

---

## 🏗️ Architecture

```
User Input (Topic)
        │
        ▼
┌──────────────────┐
│  Planner Agent   │  → Breaks topic into subtopics
└──────────────────┘
        │
        ▼
┌──────────────────┐
│ Researcher Agent │  → Gathers detailed information
└──────────────────┘
        │
        ▼
┌──────────────────┐
│  Writer Agent    │  → Produces structured report
└──────────────────┘
        │
        ▼
   Final Output
```

Execution is **sequential**, ensuring logical flow and dependency-aware task completion.

---

## 🧩 Agents Description

### 🧭 Planner Agent

* Role: Research Planner
* Responsibility: Break complex topics into logical subtopics
* Output: Structured research outline

### 🔍 Researcher Agent

* Role: Web Researcher
* Responsibility: Generate detailed research points for each subtopic
* Output: Bullet-pointed research with explanations

### ✍️ Writer Agent

* Role: Research Writer
* Responsibility: Convert research into a clean, readable article
* Output: Final structured research report

---

## 🛠️ Tech Stack

| Category               | Technology                      |
| ---------------------- | ------------------------------- |
| Language               | Python 3.11                     |
| Agent Framework        | CrewAI                          |
| LLM Provider           | Groq (LLaMA models)             |
| Orchestration          | Sequential Multi-Agent Workflow |
| Containerization       | Docker & Docker Compose         |
| Environment Management | python-dotenv                   |

---

## 📂 Project Structure

```
Autonomous-Web-Research-Agent/
│
├── app/
│   ├── main.py          # Entry point
│   ├── agents.py        # Agent definitions
│   ├── tasks.py         # Task definitions
│   ├── requirements.txt
│   ├── Dockerfile
│
├── docker-compose.yml
├── .env                 # API keys (not committed)
└── README.md
```

---

## 🚀 How to Run the Project

### 1️⃣ Prerequisites

* Docker Desktop installed and running
* Groq API key

### 2️⃣ Setup Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```


---

### 3️⃣ Build and Run

```bash
docker compose down
docker compose up --build
```

The agents will start automatically and generate the research output in the console.

---

## 📄 Sample Output (Excerpt)

```
FINAL OUTPUT
================================================================================
# Introduction to AI in Healthcare
Artificial Intelligence (AI) is transforming healthcare by improving diagnosis,
personalized medicine, and operational efficiency...
```

---

## 🧠 Key Concepts Demonstrated

* Agentic AI architecture
* Role-based agent design
* Task dependency handling
* LLM-powered reasoning
* Dockerized AI systems

---

## 🧪 Future Enhancements

* 🔗 Real web search tools (DuckDuckGo / Tavily)
* 📚 Source validation & citations
* 🔁 Autonomous feedback loops
* 📄 Export output to PDF / Markdown
* ☁️ Cloud deployment (AWS / GCP)


## 👤 Author

**Yuvaraj Kate**
BE Computer Engineering | PG Diploma Big Data Analytics

---


