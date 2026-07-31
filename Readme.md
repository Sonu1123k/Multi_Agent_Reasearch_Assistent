# 🚀 Autonomous AI Research Platform

[![Live Demo](https://img.shields.io/badge/Live_Demo-Coming_Soon-blue?style=for-the-badge)](#)
[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white)](#)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](#)
[![LangChain](https://img.shields.io/badge/LangChain-0.3.0+-green?style=for-the-badge)](#)

An intelligent, full-stack web application that orchestrates multiple AI agents to conduct deep web research, scrape relevant content, synthesize comprehensive reports, and critically evaluate its own findings.

Built with **LangChain**, **FastAPI**, and an interactive frontend, this system acts as an autonomous research assistant — turning a simple topic into a vetted, production-grade PDF report.

---

## 📸 Application Preview

### 🖥️ Studio Dashboard (Landing Page)
![Landing Page](assets/Screenshot%20(22645).png)

### 🤖 Multi-Agent Execution Pipeline (Asynchronous Parsing)
![Processing State](assets/Screenshot%20(22646).png)

### 📊 Synthesized Intelligence Report & Critic Review
![Final Results View](assets/Screenshot%20(22648).png)

---

## ✨ Key Features

| Component | Description |
|---|---|
| 🔍 **Search Agent** | Uses the Tavily Search API to find recent, high-quality research sources |
| 📖 **Reader Agent** | Scrapes and cleans article content using BeautifulSoup |
| ✍️ **Writer Chain** | Synthesizes findings into structured, professional Markdown reports |
| ⚖️ **Critic Chain** | Reviews generated reports, assigns quality scores, and suggests improvements |
| ⚡ **Async Processing** | Serves the research report first while critic evaluation runs in the background |
| 📄 **PDF Export** | One-click download of research and critic reports via html2pdf.js |
| 🌐 **Full-Stack Architecture** | FastAPI backend, LangChain agent orchestration, and a modern frontend UI |

---

## 🛠️ Technology Stack

**Backend:** Python 3.10+, FastAPI, Uvicorn, LangChain, LCEL, Tavily API, BeautifulSoup4
**LLMs:** Google Gemini, Mistral AI
**Frontend:** HTML5, CSS3, JavaScript, Marked.js, html2pdf.js

---

## 📂 Project Structure

```text
multi-agent-research-studio/
├── assets/              # Application screenshots for documentation
│   ├── Screenshot (22645).png
│   ├── Screenshot (22646).png
│   ├── Screenshot (22647).png
│   └── Screenshot (22648).png
├── static/              # Frontend assets
│   ├── index.html
│   ├── style.css
│   └── script.js
├── agents.py
├── pipeline.py
├── tools.py
├── main.py
├── requirements.txt
└── .env
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone <repository-url>
cd multi-agent-research-studio
```

### 2. Create a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:
```env
TAVILY_API_KEY=your_tavily_api_key
MISTRAL_API_KEY=your_mistral_api_key
```

If using Gemini instead:
```env
TAVILY_API_KEY=your_tavily_api_key
GOOGLE_API_KEY=your_google_api_key
```

---

## 🚀 Running the Application

Start the FastAPI server:
```bash
python main.py
```
or
```bash
uvicorn main:app --reload
```

- **App:** `http://127.0.0.1:8000`
- **Swagger API Docs:** `http://127.0.0.1:8000/docs`

---

## 💡 How It Works

1. User enters a research topic (e.g. *"Impact of AI on Healthcare Industry"*)
2. The **Search Agent** collects relevant sources
3. The **Reader Agent** scrapes website content
4. The **Writer Chain** generates a structured research report
5. The **Critic Chain** evaluates the report's quality
6. The user downloads the final report as a PDF

---

## 🌐 Deployment (Render)

**Build command**
```bash
pip install -r requirements.txt
```

**Start command**
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

**Environment variables**
```env
TAVILY_API_KEY=your_key
MISTRAL_API_KEY=your_key
```
or
```env
TAVILY_API_KEY=your_key
GOOGLE_API_KEY=your_key
```

---

## 🎯 Future Improvements

- [ ] Memory-enabled agents
- [ ] Vector database integration
- [ ] Multi-LLM routing
- [ ] Agent collaboration graphs
- [ ] Research history storage
- [ ] User authentication
- [ ] Team workspace support
- [ ] Real-time streaming responses
- [ ] Citation generation
- [ ] RAG pipeline integration

---

## 🔒 Security Features

- Environment variable protection
- API key isolation
- Backend-only LLM calls
- Secure FastAPI endpoints

---

## 👨‍💻 Author

**Sonu Kumar**
[GitHub](https://github.com/Sonu1123k) • [LeetCode](https://leetcode.com/Sonuyad01) • [linkedin](https://www.linkedin.com/in/sonu1123k)

---

## ⭐ Support

If you found this project useful, consider starring the repository, forking it, contributing, or sharing it with others.
