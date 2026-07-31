# 🚀 Autonomous Multi-Agent AI Research Studio

[![Live Demo](https://img.shields.io/badge/Live_Demo-Coming_Soon-blue?style=for-the-badge)](#)
[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white)](#)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](#)
[![LangChain](https://img.shields.io/badge/LangChain-0.3.0+-green?style=for-the-badge)](#)

An intelligent, full-stack web application that orchestrates multiple AI agents to conduct deep web research, scrape relevant content, synthesize comprehensive reports, and critically evaluate its own findings.

Built with **LangChain**, **FastAPI**, and a sleek, interactive frontend, this system acts as your personal AI research team, capable of taking a simple topic and turning it into a vetted, production-grade PDF report.

**🔗 Live Project URL:** [https://multi-agent-reasearch-assistent.onrender.com](https://multi-agent-reasearch-assistent.onrender.com)

**🔗 GitHub Repository:** [https://github.com/ashishjaiswar21/Multi_Agent_Reasearch_Assistent](https://github.com/ashishjaiswar21/Multi_Agent_Reasearch_Assistent)

---

## 📸 Application Preview

### 🖥️ Studio Dashboard (Landing Page)
![Landing Page](assets/Screenshot%20(22645).png)

### 🤖 Multi-Agent Execution Pipeline (Asynchronous Parsing)
![Processing State](assets/Screenshot%20(22646).png)

### 📊 Synthesized Intelligence Report & Critic Review
![Final Results View](assets/Screenshot%20(22648).png)

---

# ✨ Key Features

### 🔍 Search Agent
- Uses Tavily Search API
- Finds recent and relevant web sources
- Collects high-quality research links

### 📖 Reader Agent
- Uses BeautifulSoup for scraping
- Extracts article content
- Removes unnecessary HTML noise

### ✍️ Writer Chain
- Synthesizes collected information
- Generates structured Markdown reports
- Produces professional research summaries

### ⚖️ Critic Chain
- Reviews generated reports
- Assigns quality scores
- Suggests improvements

### ⚡ Asynchronous Processing
- Research report appears first
- Critic evaluation runs in background
- Improves overall user experience

### 📄 PDF Export
- One-click report download
- Uses html2pdf.js
- Download research and critic reports

### 🌐 Full Stack Architecture
- FastAPI Backend
- LangChain Agent Orchestration
- Modern Frontend UI

---

# 🛠️ Technology Stack

## Backend
- Python 3.10+
- FastAPI
- Uvicorn
- LangChain
- LCEL
- Tavily API
- BeautifulSoup4

## LLMs
- Google Gemini
- Mistral AI

## Frontend
- HTML5
- CSS3
- JavaScript
- Marked.js
- html2pdf.js

---

# 📂 Project Structure

```text
multi-agent-research-studio/
│
├── assets/                     # Application screenshots for documentation
│   ├── Screenshot (22645).png
│   ├── Screenshot (22646).png
│   ├── Screenshot (22647).png
│   └── Screenshot (22648).png
│
├── static/                     # Frontend Assets
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── agents.py
├── pipeline.py
├── tools.py
├── main.py
├── requirements.txt
└── .env
---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/ashishjaiswar21/Multi_Agent_Reasearch_Assistent

cd multi-agent-research-studio
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Mac/Linux

```bash
python -m venv .venv

source .venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file:

```env
TAVILY_API_KEY=your_tavily_api_key

MISTRAL_API_KEY=your_mistral_api_key
```

### If Using Gemini

```env
TAVILY_API_KEY=your_tavily_api_key

GOOGLE_API_KEY=your_google_api_key
```

---

# 🚀 Run Application

Start FastAPI server:

```bash
python main.py
```

Or:

```bash
uvicorn main:app --reload
```

---

## Open Application

```text
http://127.0.0.1:8000
```

---

## Swagger API Docs

```text
http://127.0.0.1:8000/docs
```

---

# 💡 How It Works

### Step 1

User enters a research topic:

```text
Impact of AI on Healthcare Industry
```

### Step 2

Search Agent collects relevant sources.

### Step 3

Reader Agent scrapes website content.

### Step 4

Writer Chain generates research report.

### Step 5

Critic Chain evaluates report quality.

### Step 6

User downloads PDF report.

---

# 🌐 Deployment Guide

## Deploy on Render

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

---

## Environment Variables on Render

```env
TAVILY_API_KEY=your_key

MISTRAL_API_KEY=your_key
```

OR

```env
TAVILY_API_KEY=your_key

GOOGLE_API_KEY=your_key
```

---

# 🎯 Future Improvements

- [ ] Memory-enabled agents
- [ ] Vector Database Integration
- [ ] Multi-LLM Routing
- [ ] Agent Collaboration Graphs
- [ ] Research History Storage
- [ ] User Authentication
- [ ] Team Workspace Support
- [ ] Real-time Streaming Responses
- [ ] Citation Generation
- [ ] RAG Pipeline Integration

---

# 🔒 Security Features

- Environment Variable Protection
- API Key Isolation
- Backend-only LLM Calls
- Secure FastAPI Endpoints

---

# 👨‍💻 Author

### Ashish Kumar (Ashish Jaiswar)

**GitHub:**
https://github.com/ashishjaiswar21

**LinkedIn:**
(https://www.linkedin.com/in/ashishjaiswar21/)

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🛠️ Contribute to the project

📢 Share with others

---

## 📜 License

This project is licensed under the MIT License.