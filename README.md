# Multi-Agent Research System

## Overview

Multi-Agent Research System is an AI-powered research assistant that automates the process of gathering, analyzing, and summarizing information from the web. The system combines Large Language Models (LLMs), web search, content extraction, report generation, and evaluation into a single automated workflow.

Built using LangChain, Google Gemini API, Tavily Search, BeautifulSoup, and Streamlit, the system performs end-to-end research by collecting information from multiple online sources, generating structured reports, and evaluating report quality through an AI-powered critic.

---

## Features

* Automated web research using Tavily Search API
* Real-time information retrieval from the internet
* Multi-source content extraction using BeautifulSoup
* AI-powered report generation using Gemini
* Automated report evaluation and critique
* Interactive Streamlit web interface
* Source-backed research reports
* Modular and extensible architecture

---

## Architecture

```text
User Query
     │
     ▼
Streamlit UI
     │
     ▼
Tavily Search API
     │
     ▼
URL Extraction
     │
     ▼
Multi-Source Web Scraping
     │
     ▼
Research Aggregation
     │
     ▼
Writer Chain (Gemini)
     │
     ▼
Research Report
     │
     ▼
Critic Chain (Gemini)
     │
     ▼
Feedback & Evaluation
```

---

## Technology Stack

### AI & LLM

* LangChain
* Google Gemini API

### Search & Retrieval

* Tavily Search API

### Web Scraping

* BeautifulSoup
* Requests

### Frontend

* Streamlit

### Utilities

* Python
* dotenv
* Rich

---

## Project Structure

```text
Multi-Agent-Research-System/
│
├── app.py
├── agents.py
├── pipeline.py
├── tools.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

## How It Works

### 1. Web Search

The user enters a research topic through the Streamlit interface or command line. Tavily Search retrieves recent and relevant information from the web.

### 2. URL Extraction

Relevant URLs are extracted from the search results and prepared for content collection.

### 3. Multi-Source Content Extraction

The system scrapes multiple web pages using BeautifulSoup and removes unnecessary HTML elements to obtain clean textual content.

### 4. Research Aggregation

Content from multiple sources is combined into a unified research context.

### 5. Report Generation

The Writer Chain analyzes the collected information and generates a structured report containing:

* Introduction
* Methodology
* Key Findings
* Comparative Analysis
* Conclusion
* Sources

### 6. Report Evaluation

The Critic Chain reviews the generated report and provides:

* Overall Score
* Strengths
* Areas for Improvement
* Final Verdict

---

## Installation

### Clone Repository

```bash
git clone https://github.com/aashii30/multi-agent-research-system.git
cd multi-agent-research-system
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## Run the Project

### Streamlit Web Interface

```bash
streamlit run app.py
```

### Command Line Interface

```bash
python pipeline.py
```

---

## Example Research Topics

```text
Impact of Artificial Intelligence on Healthcare

Future of Renewable Energy

Cybersecurity Threats in Cloud Computing

Impact of Russia-Ukraine Conflict on Global Energy Markets

Role of Generative AI in Software Development
```

---

## Future Enhancements

* LangGraph-based multi-agent orchestration
* Research memory and history tracking
* PDF report export
* Source credibility scoring
* Human-in-the-loop approval workflow
* Multi-LLM support
* Cloud deployment

---

## Author

**Aashi Srivastava**

B.Tech Computer Science and Engineering (Cyber Security)
SRM Institute of Science and Technology

GitHub: https://github.com/aashii30
