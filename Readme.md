# 🤖 AI Tech Lead Assistant

**A sophisticated multi-agent system built with LangGraph to orchestrate architecture planning, review, and estimation for software projects.**

---

## 🌟 Overview

**AI Tech Lead Assistant** is a state-of-the-art tool designed to simulate the decision-making process of a Senior Engineering Leader. By utilizing a specialized **Multi-Agent Orchestration** pattern, it breaks down complex project requirements into structured architectural plans, performs risk assessments, and provides realistic delivery estimations.

At its core, the system uses **LangGraph** to manage the state and flow between specialized agents, ensuring that each step of the process is handled by a focused LLM instance with a specific persona.

---

## 📸 Sample Screenshots

### 1. Landing Page
![Landing Page](screenshots/1_LandingPage.png)

### 2. Full Report & Architecture Diagram
![Full Report Documentation With Architecture Diagram](screenshots/2_Full%20Report%20Documentation%20With%20Architecture%20Diagram.png)

### 3. Architecture Data Analysis
![Architecture Data](screenshots/3_Architecture%20Data.png)

### 4. Project Delivery Estimate
![Estimate](screenshots/4_Estimate.png)

### 5. Automated Testing & Coverage
![Test Coverage Report](screenshots/5_TestCoverage.png)

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **User Interface** | [Streamlit](https://streamlit.io/) |
| **Orchestration** | [LangGraph](https://github.com/langchain-ai/langgraph) |
| **LLM Provider** | [Groq](https://groq.com/) |
| **Models** | Llama 3.3 70B, Llama 3.1 (70B & 8B) |
| **Logic** | Python 3.10+ |
| **Data Format** | JSON (Strict Schema Enforcement) |

---

## 📐 Architecture Diagrams

### 1. Multi-Agent Workflow
The system utilizes a directed graph where agents act as nodes. The flow is dynamic, using conditional edges to skip or include review steps based on the project's complexity.

```mermaid
graph TD
    User([User Requirement]) --> UI[Streamlit UI]
    UI --> Main[main.py: run]
    Main --> Pipeline[LangGraph Pipeline]
    
    subgraph Agents
        Planner[Planner Agent]
        Reviewer[Reviewer Agent]
        Estimator[Estimator Agent]
        Synthesizer[Synthesizer Agent]
    end
    
    Pipeline --> Planner
    Planner -- Decision: microservices? --> Reviewer
    Planner -- Decision: other --> Estimator
    Reviewer --> Estimator
    Estimator --> Synthesizer
    
    Planner -.-> Memory[(Memory Store)]
    Reviewer -.-> LLM[Groq API]
    Estimator -.-> LLM
    Planner -.-> LLM
    Synthesizer -.-> LLM
    
    Synthesizer --> Result[Final Markdown Report]
    Result --> UI
```

### 2. Functional Component Interaction
```mermaid
graph LR
    subgraph Core
        P[pipeline.py] --> S[StateGraph]
    end
    
    subgraph Logic
        A[agents/] --> T[tools/llm.py]
        T --> API[Groq]
    end
    
    subgraph Persistence
        A --> M[memory/memory_store.py]
    end
    
    subgraph Interface
        UI[ui/app.py] --> M1[main.py]
        M1 --> P
    end
```

---

## 📁 Project Structure

```text
.
├── src/                # Entire source code
│   ├── agents/         # Specialist Agent definitions
│   │   ├── estimator_agent.py
│   │   ├── planner_agent.py
│   │   ├── reviewer_agent.py
│   │   └── synthesizer_agent.py
│   ├── config/         # System configuration
│   │   └── settings.py
│   ├── graph/          # LangGraph Orchestration
│   │   └── pipeline.py
│   ├── memory/         # Context management
│   │   └── memory_store.py
│   ├── schemas/        # Data validation
│   │   └── output_schema.py
│   ├── tools/          # Reusable tools
│   │   └── llm.py
│   ├── ui/             # Frontend application
│   │   └── app.py
│   └── main.py         # Internal entry point
├── tests/              # Automated Test Suite
│   ├── e2e/            # End-to-End full pipeline tests
│   └── unit/           # Specialized component tests
├── screenshots/        # Project screenshots
├── pytest.ini          # Pytest configurations
├── requirements.txt    # Project dependencies
└── Readme.md           # Project documentation
```

---

## 🔄 Functional Flow

1.  **Requirement Ingestion**: The user enters a natural language project description or uploads supporting **PDF/DOCX documents** into the **Streamlit Dashboard**.
2.  **Architecture Planning**: The `Planner Agent` (Senior Tech Lead) parses the combined text input and generates a structured JSON architecture including components and a recommended tech stack.
3.  **Conditional Routing**:
    -   If the plan involves **Microservices**, the graph routes to the `Reviewer Agent`.
    -   Otherwise, it skips directly to the `Estimator Agent` to save tokens and time.
4.  **Specialized Review**: The `Reviewer Agent` examines the planned architecture for risks and suggests architectural improvements.
5.  **Project Estimation**: The `Estimator Agent` calculates the expected timeline, team composition, and overall project complexity.
6.  **Report Synthesis**: The **Synthesizer Agent** aggregates all technical data from previous steps into a cohesive, professional-grade Markdown report, including formatted tables and architectural recommendations.
7.  **Output Display**: The system ensures all outputs are validated and renders the final report and data metrics in an interactive format in the UI.

---

## 🚀 How to Run

### Prerequisites
- Python 3.10 or higher
- A [Groq API Key](https://console.groq.com/keys)

### Step 1: Installation
Clone the repository and install the required dependencies:
```bash
pip install -r requirements.txt
```

### Step 2: Configuration
Copy the `.env.example` file to `.env` and fill in your **Groq API Key**:
```bash
cp .env.example .env
```

Edit the `.env` file:
```env
GROQ_API_KEY=your-actual-key-here
```

### Step 3: Launch the UI
Run the Streamlit application:
```bash
streamlit run src/ui/app.py
```

### Step 4: Access the Dashboard
Open your browser and navigate to the local URL (typically `http://localhost:8501`).

---

## 🧪 Testing

This project uses `pytest` for unit and end-to-end testing, alongside `pytest-cov` for assessing test coverage spanning agents, graph pipelines, internal schemas, and tools.

### Running Tests
To run the automated tests locally, run:
```bash
python3 -m pytest tests/
```

### Checking Test Coverage
To generate a test coverage report mapped to all modules and view missing path breakdowns, run:
```bash
python3 -m pytest tests/ --cov=src --cov-report=term-missing
```

**Sample Output:**
```text
===================================== tests coverage =====================================
____________________ coverage: platform linux, python 3.13.11-final-0 ____________________

Name                              Stmts   Miss  Cover   Missing
---------------------------------------------------------------
src/__init__.py                       0      0   100%
src/agents/__init__.py                0      0   100%
src/agents/estimator_agent.py         5      0   100%
src/agents/planner_agent.py          10      0   100%
src/agents/reviewer_agent.py          5      0   100%
src/agents/synthesizer_agent.py       5      0   100%
src/graph/pipeline.py                21      0   100%
...
---------------------------------------------------------------
TOTAL                               335    122    64%
=================================== 28 passed in 2.07s ===================================
```

---

## 🌟 Key Features

-   **Document Ingestion**: Supports uploading PDF and Word (.docx) documents to provide deeper context for requirements analysis.
-   **Intelligent Routing**: Skips unnecessary steps for simple monolithic projects while adding deep review layers for complex microservices.
-   **Model Fallback**: Automatically tries multiple models (Llama 3.3 70B -> Llama 3.1 70B -> Llama 3.1 8B) if the primary model is unavailable.
-   **Contextual Memory**: Remembers previous requirements to maintain consistency across a session.
-   **Structured Output**: Every agent output is strictly validated as JSON, making it ready for integration with other systems.

---

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.