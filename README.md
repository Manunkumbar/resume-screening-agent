# resume-screening-agent
AI-powered Resume Screening Agent using Python and IBM watsonx Orchestrate ADK
# Resume Screening Agent

An AI-powered Resume Screening Agent built using **Python and IBM watsonx Orchestrate ADK**. The agent helps recruiters evaluate candidate resumes against job descriptions by extracting technical skills, identifying matching and missing skills, calculating a skill-match percentage, and generating structured screening observations.

The project demonstrates how to build custom Python tools and integrate them with an AI agent using IBM watsonx Orchestrate.

## Project Overview

Recruiters often need to evaluate multiple resumes against specific job requirements. Manually comparing technical skills can be time-consuming.

This project automates the initial skill-based screening process using Python tools orchestrated by an AI agent.

### Key Features

- **Resume Parsing:** Extract text from PDF resumes using PyPDF.
- **Skill Extraction:** Identify technical skills from candidate resumes.
- **Job Description Analysis:** Extract required technical skills from job descriptions.
- **Skill Matching:** Compare candidate skills against job requirements.
- **Match Percentage:** Calculate the percentage of required skills found in the resume.
- **Missing Skill Identification:** Highlight skills that are not present in the resume.
- **Screening Report:** Generate structured JSON reports locally.
- **AI Agent Integration:** Use IBM watsonx Orchestrate ADK to invoke custom Python tools.
- **Production Deployment:** Deploy and interact with the agent through IBM watsonx Orchestrate.

## Architecture

```text
                 Recruiter
                     |
                     v
          Resume + Job Description
                     |
                     v
       IBM watsonx Orchestrate Agent
                     |
                     v
          Custom Python ADK Tool
              screen_candidate
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Skill      Job Skill    Matching
      Extraction  Extraction    Engine
          |          |          |
          +----------+----------+
                     |
                     v
             Screening Results
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Matched    Missing     Match
       Skills     Skills    Percentage
                     |
                     v
           Screening Observation
```

**Note:** The local PDF parser and JSON report generator are implemented as separate Python components. The currently deployed ADK tool accepts extracted resume text and job description text as inputs.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend development |
| IBM watsonx Orchestrate ADK | AI agent development and orchestration |
| Python Decorators (`@tool`) | Register custom Python tools |
| PyPDF | PDF text extraction |
| Regular Expressions | Technical skill extraction |
| JSON | Structured screening results and reports |
| Git & GitHub | Source code management |

## Project Structure

```text
resume-screening-agent/
│
├── agents/
│   └── resume_screening_agent.yaml
│
├── tools/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── jd_matcher.py
│   ├── report_generator.py
│   └── screening_tool.py
│
├── data/
│
├── sample_resumes/
│
├── reports/
│
├── test_resume_parser.py
├── test_skill_extractor.py
├── test_jd_matcher.py
├── test_report_generator.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works

### 1. Resume Parsing

The resume parser extracts text from PDF documents.

**File:** `tools/resume_parser.py`

Uses PyPDF to read PDF pages and extract their text content.

### 2. Technical Skill Extraction

**File:** `tools/skill_extractor.py`

Identifies technical skills from the extracted resume text using a predefined technical skills dictionary and regular expressions.

Example skills:
- Python
- Golang
- FastAPI
- PostgreSQL
- AWS
- Docker
- Kafka
- Redis

### 3. Job Description Matching

**File:** `tools/jd_matcher.py`

Compares the candidate's extracted skills against the skills required in the job description.

The matching percentage is calculated using:

```text
Match Percentage =
(Matched Required Skills / Total Required Skills) * 100
```

### 4. Screening Report Generation

**File:** `tools/report_generator.py`

Generates a structured JSON report containing:

- Candidate name
- Extracted technical skills
- Matched skills
- Missing skills
- Skill-match percentage
- Screening observation

Reports are saved locally in the `reports/` directory.

### 5. IBM watsonx Orchestrate Integration

**File:** `tools/screening_tool.py`

The `screen_candidate` Python function is registered as a custom IBM watsonx Orchestrate tool using the ADK `@tool` decorator.

The AI agent invokes this tool to perform candidate screening.

**Agent configuration:** `agents/resume_screening_agent.yaml`

The agent uses:
- IBM watsonx Orchestrate native agent framework
- ReAct Core agent style
- GPT-OSS-120B model through the Groq provider
- Custom Python screening tool

## Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Visual Studio Code (recommended)
- IBM watsonx Orchestrate account with ADK access
- IBM watsonx Orchestrate API credentials for cloud integration

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/resume-screening-agent.git

cd resume-screening-agent
```

### 2. Create a Virtual Environment

```bash
python3.12 -m venv .venv
```

Activate the environment.

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure IBM watsonx Orchestrate ADK

Connect your IBM SaaS environment:

```bash
orchestrate env add \
  -n resume-screening \
  -u "YOUR_SERVICE_INSTANCE_URL" \
  --type mcsp \
  --activate
```

Enter your IBM API key when prompted.

Verify the connection:

```bash
orchestrate env list
```

### 5. Import the Custom Python Tool

```bash
orchestrate tools import \
  -k python \
  -f tools/screening_tool.py
```

Verify tool registration:

```bash
orchestrate tools list
```

### 6. Import the AI Agent

```bash
orchestrate agents import \
  -f agents/resume_screening_agent.yaml
```

Verify the agent:

```bash
orchestrate agents list
```

### 7. Deploy the Agent

Open IBM watsonx Orchestrate in your browser.

1. Navigate to Active inventory → Agents.
2. Open `resume_screening_agent`.
3. Review the agent configuration and registered Python tool.
4. Create an agent version.
5. Navigate to Deploy.
6. Complete the deployment process.
7. Open Chat and select the deployed agent.

## Example Usage

### Sample Resume

```text
Python Developer with 4 years of experience.

Technical Skills:
Python, FastAPI, PostgreSQL,
AWS, Docker, Redis.
```

### Sample Job Description

```text
Looking for a Python Backend Developer.

Required Skills:
Python, FastAPI, PostgreSQL,
AWS, Docker, Kafka.
```

### Expected Screening Result

```text
Candidate Technical Skills:
- Python
- FastAPI
- PostgreSQL
- AWS
- Docker
- Redis

Matched Skills:
- Python
- FastAPI
- PostgreSQL
- AWS
- Docker

Missing Skills:
- Kafka

Skill Match Percentage:
83.33%

Screening Observation:
The candidate possesses five of the six
required technical skills.
```

The percentage represents technical skill overlap only. It is not a hiring probability or an automatic hiring recommendation.

## Running Local Tests

The individual Python components can be tested independently.

**Resume Parser**

```bash
python test_resume_parser.py
```

**Skill Extractor**

```bash
python test_skill_extractor.py
```

**Job Description Matcher**

```bash
python test_jd_matcher.py
```

**Report Generator**

```bash
python test_report_generator.py
```

## Current Limitations

- Skill extraction currently uses a predefined technical skills dictionary.
- Skill matching uses normalized exact matching rather than