# 🚀 AI Multi-Agent Research & Report Generator

## 📌 Overview

This project is an **Agentic AI system** that generates structured research reports from a given topic using multiple specialized AI agents.

Unlike traditional single-response systems, this project follows a **multi-agent pipeline architecture**, where each agent performs a specific task such as research, summarization, validation, and report generation.

---

## 🧠 Key Features

* 🤖 Multi-Agent Architecture (Agentic AI)
* ⚡ FastAPI backend for scalable APIs
* 🧩 Pydantic models for structured request/response handling
* 🔄 Pipeline-based agent orchestration
* 📄 Structured report generation:

  * Introduction
  * Key Points
  * Examples
  * Conclusion
* 🔐 Environment-based configuration using `.env`

---

## 🏗️ Architecture

````markdown
```text
User → FastAPI API → Pipeline Service → AI Agents → LLM → Report


---

## 🤖 Agents

* **Research Agent** → Collects detailed information
* **Summarizer Agent** → Converts raw data into key insights
* **Fact Checker Agent** → Validates and improves accuracy
* **Report Generator Agent** → Produces final structured report

---

## 🛠️ Tech Stack

* **Backend:** Python (FastAPI)
* **AI Integration:** OpenAI API
* **Data Models:** Pydantic
* **Server:** Uvicorn
* **Config Management:** python-dotenv

---

## 📂 Project Structure

```text
ai-multi-agent-research-generator/
│
├── app/
│   ├── main.py
│   ├── api/
│   │   └── report_controller.py
│   ├── agents/
│   │   ├── research_agent.py
│   │   ├── summarizer_agent.py
│   │   ├── fact_checker_agent.py
│   │   └── report_generator_agent.py
│   ├── models/
│   │   ├── report_request.py
│   │   └── report_response.py
│   ├── services/
│   │   └── pipeline_service.py
│   ├── config/
│   │   └── settings.py
│   └── utils/
│       └── llm_client.py
│
├── tests/
│   └── test_pipeline.py
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── run.py
```

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/binnushivani/ai-multi-agent-research-generator.git
cd ai-multi-agent-research-generator
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_api_key_here
```

---

### 4️⃣ Run the Application

```bash
python run.py
```

---

## 🚀 API Usage

### Endpoint

```
POST /generate
```

### Request Body

```json
{
  "topic": "Microservices Architecture"
}
```

### Response

```json
{
  "topic": "Microservices Architecture",
  "report": "Structured AI-generated report..."
}
```

---

## 📸 API Documentation

Once the server is running, open:

```
http://127.0.0.1:8000/docs
```

---

## 🧠 How It Works

The system uses a **pipeline-based multi-agent workflow**:

1. Research Agent gathers information
2. Summarizer Agent extracts key points
3. Fact Checker validates content
4. Report Generator formats final output

Each agent has a **single responsibility**, making the system modular and scalable.

---

## 🔥 Future Enhancements

* 📂 Add RAG (PDF / URL input support)
* 🧠 Add memory-enabled agents
* ⚡ Streaming responses
* 🗄️ Database integration (store reports)
* 🌐 Full-stack UI integration

---

## 📄 Resume Highlights

* Developed a **multi-agent AI system** using FastAPI and LLMs
* Designed a **pipeline-based agent orchestration architecture**
* Implemented **Pydantic models for structured API validation**
* Built a modular and scalable backend system

---

## 🤝 Contribution

Contributions are welcome! Feel free to fork and improve the project.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
