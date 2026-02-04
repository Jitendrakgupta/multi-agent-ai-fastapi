# 🤖 Multi-Agent AI System using FastAPI

This project demonstrates a **Multi-Agent AI architecture** with task delegation using:

- 🧠 Planner Agent (creates step-by-step plan)
- ⚡ Executor Agent (executes each task)
- 🧩 Shared Memory system
- 🌐 FastAPI backend
- 🔗 OpenAI API integration

---

## 🚀 Features

✔ Multi-agent communication  
✔ Planner → Executor delegation  
✔ Context sharing via memory  
✔ REST API with FastAPI  
✔ Swagger UI testing  
✔ Modular project structure  

---

## 🏗️ Architecture

User Goal → Planner Agent → Task List → Executor Agent → Results → Final Output

---

## 📁 Project Structure
multi_agent_ai_app/
│
├── app/
│ ├── main.py # FastAPI app
│ ├── agents.py # Planner & Executor agents
│ ├── memory.py # Shared memory
│ └── llm.py # OpenAI API connection
│
├── requirements.txt
├── .gitignore
└── README.md


---

## ⚙️ Setup & Run

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt

2️⃣ Add API key

Create .env file:

OPENAI_API_KEY=your_key_here
3️⃣ Start server

uvicorn app.main:app --reload

Open browser:

http://127.0.0.1:8000/docs
🧪 Test API

POST → /run-task/

Example goal:
"Create a business plan for AI SaaS"

🧠 Tech Stack

Python

FastAPI

OpenAI API

Multi-Agent System Design

🎯 Learning Outcome

This project demonstrates:

Agentic AI systems

Delegation patterns

Backend API development

Production-ready structure
