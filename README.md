# Multi-Agent Research System

## Overview

Multi-Agent Research System is an AI-powered research assistant that automates the process of gathering, analyzing, and summarizing information from the web. The system uses multiple AI-driven components along with external tools to search for relevant information, extract content from web pages, generate structured research reports, and provide critical feedback on the generated reports.

## Features

* Automated web research using Tavily Search
* Real-time information retrieval from the internet
* Web page content extraction using BeautifulSoup
* AI-generated research reports
* Automated report evaluation and critique
* Modular agent-based architecture
* Easy integration with different LLM providers

---

## Architecture

```text
User Topic
     │
     ▼
Search Agent
     │
     ▼
Web Search Tool (Tavily)
     │
     ▼
Search Results
     │
     ▼
URL Extraction
     │
     ▼
Web Scraper (BeautifulSoup)
     │
     ▼
Scraped Content
     │
     ▼
Writer Chain
     │
     ▼
Research Report
     │
     ▼
Critic Chain
     │
     ▼
Feedback & Evaluation
```

---

## Technology Stack

### AI & Agent Framework

* LangChain
* Google Gemini API

### Search & Retrieval

* Tavily Search API

### Web Scraping

* BeautifulSoup
* Requests

### Utilities

* Python
* dotenv
* Rich

---

## Project Structure

```text
Multi-Agent-Research-System/
│
├── agents.py
├── tools.py
├── pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How It Works

### 1. Search Agent

The Search Agent receives a research topic and uses the Tavily Search Tool to gather recent and relevant information from the web.

### 2. Content Extraction

Relevant URLs are extracted from the search results and passed to the scraping module. BeautifulSoup removes unnecessary HTML elements and extracts clean text content.

### 3. Report Generation

The Writer Chain analyzes the collected information and generates a structured research report containing:

* Introduction
* Key Findings
* Conclusion
* Sources

### 4. Report Evaluation

The Critic Chain reviews the generated report and provides:

* Overall score
* Strengths
* Areas for improvement
* Final verdict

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

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## Run the Project

```bash
python pipeline.py
```

Example:

```text
Enter a research topic:
Impact of Artificial Intelligence on Healthcare
```

The system will:

1. Search the web
2. Extract detailed content
3. Generate a research report
4. Evaluate the report

---

## Future Enhancements

* Streamlit Web Interface
* Multi-Agent Orchestration using LangGraph
* Report Export to PDF
* Source Ranking and Filtering
* Research History Storage
* Multi-LLM Support
* Deployment on Cloud Platforms

---

## Author

**Aashi Srivastava**

B.Tech Computer Science and Engineering (Cyber Security)
SRM Institute of Science and Technology

GitHub: https://github.com/aashii30
