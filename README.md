# 🚀 Agentic Profile Matching System using RAG & LangGraph

An intelligent AI-powered recruitment system that automates resume screening, candidate ranking, skill-gap analysis, and hiring recommendations using **Retrieval-Augmented Generation (RAG)**, **Vector Search**, and **LangGraph workflow orchestration**.

This project simulates a real-world recruiter assistant capable of understanding job requirements, retrieving relevant resumes, evaluating candidates, and generating hiring recommendations automatically.

---

# 📌 Project Overview

Recruiters often receive hundreds of resumes for a single job opening.

Manual screening is:

- Time-consuming
- Error-prone
- Difficult to scale

This project solves the problem by building an intelligent recruitment pipeline that:

1. Extracts requirements from recruiter queries
2. Retrieves relevant resumes using semantic search
3. Ranks candidates based on skills and experience
4. Performs deep candidate analysis
5. Identifies missing skills
6. Generates hiring recommendations
7. Produces a recruiter-friendly report

---

# 🎯 Objectives

- Automate candidate screening
- Improve recruiter efficiency
- Perform semantic resume matching
- Filter candidates based on experience
- Identify skill gaps
- Generate hiring recommendations
- Demonstrate Agentic AI workflows using LangGraph

---

# 🏗️ System Architecture

```text
Recruiter Query
       │
       ▼
Requirement Extraction
       │
       ▼
Embedding Generation
       │
       ▼
ChromaDB Vector Search
       │
       ▼
Resume Retrieval
       │
       ▼
Candidate Ranking
       │
       ▼
Initial Screening
       │
       ▼
Deep Analysis
       │
       ▼
Skill Gap Analysis
       │
       ▼
Recommendation Engine
       │
       ▼
Final Report
```

---

# ⚙️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Core Development |
| LangGraph | Agent Workflow Orchestration |
| ChromaDB | Vector Database |
| Sentence Transformers | Embedding Generation |
| RAG | Retrieval-Augmented Generation |
| Regular Expressions | Requirement Extraction |
| CLI Interface | Recruiter Interaction |

---

# 📂 Project Structure

```text
Agentic_Profile_Matching/
│
├── data/
│   └── resumes/
│
├── db/
│
├── graph/
│   ├── builder.py
│   ├── nodes.py
│   ├── router.py
│   └── state.py
│
├── interface/
│   └── cli.py
│
├── tools/
│   ├── rag_tools.py
│   ├── requirement_tools.py
│   ├── comparison_tools.py
│   ├── interview_tools.py
│   └── skill_gap_tools.py
│
├── analysis.ipynb
├── matching_agent.py
├── requirements.txt
└── README.md
```

---

# 🧠 RAG Workflow

The project uses Retrieval-Augmented Generation (RAG) principles.

## Step 1: Resume Embedding

Resumes are converted into vector embeddings using Sentence Transformers.

## Step 2: Vector Storage

Embeddings are stored in ChromaDB.

## Step 3: Semantic Retrieval

Recruiter queries are converted into embeddings and matched against stored resume vectors.

## Step 4: Candidate Selection

Top matching resumes are retrieved for further analysis.

Benefits:

- Context-aware matching
- Better candidate retrieval
- Scalable recruitment workflow
- Reduced manual effort

---

# 🤖 LangGraph Workflow

The system is implemented as a multi-stage LangGraph workflow.

### Nodes

| Node | Responsibility |
|--------|--------------|
| parse_jd_node | Parse recruiter query |
| extract_requirements_node | Extract skills and experience |
| search_resumes_node | Retrieve resumes using vector search |
| rank_candidates_node | Score and rank candidates |
| initial_screening_node | Select top candidates |
| deep_analysis_node | Perform detailed scoring |
| skill_gap_node | Identify missing skills |
| final_recommendation_node | Generate hiring decisions |
| generate_report_node | Create final report |
| human_feedback_node | Handle recruiter feedback |

---

# 📊 Candidate Ranking Logic

Candidate scores are calculated using multiple factors.

## Skill Match Score

Points awarded for matching mandatory skills.

Example:

```text
Required:
Python, AWS

Candidate:
Python, AWS

Score += Skill Match Bonus
```

---

## Experience Score

Candidates meeting required experience receive additional points.

Example:

```text
Required Experience:
3 Years

Candidate Experience:
5 Years

Experience Bonus Applied
```

---

## Semantic Similarity Score

Calculated from vector similarity between:

- Recruiter Query
- Resume Embedding

More relevant resumes receive higher scores.

---

## Deep Analysis Score

Final score combines:

```text
Deep Score =
Match Score
+ Skill Bonus
+ Experience Bonus
```

Used for final hiring decisions.

---

# 🔍 Skill Gap Analysis

The system compares recruiter requirements with candidate skills.

Example:

```text
Required Skills:
- Python
- AWS

Candidate Skills:
- Python

Missing Skills:
- AWS
```

This enables recruiters to identify qualification gaps immediately.

---

# 📋 Hiring Recommendation Logic

Candidates are categorized based on final scores.

Example:

```python
if score >= 100:
    decision = "Hire"

elif score >= 70:
    decision = "Strong Consider"

else:
    decision = "Consider"
```

---

# ▶️ Installation

## Clone Repository

```bash
git clone https://github.com/surajtapase/Agentic-Profile-Matching.git

cd Agentic-Profile-Matching
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

Activate environment:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Project

```bash
python interface/cli.py
```

---

# 💻 Example Usage

### Recruiter Query

```text
Looking for Python AWS Developer with 3+ Experience
```

### Extracted Requirements

```text
Must Have Skills:
- Python
- AWS

Experience:
- 3+ Years
```

### Top Candidate

```text
Candidate_29.txt

Experience:
3 Years

Skills:
Python, AWS

Recommendation:
Hire
```

---

# 📈 Sample Output

```text
=== EXTRACTED REQUIREMENTS ===

Must Have Skills :
['python', 'aws']

Experience :
3+ years


=== CANDIDATE RANKING ===

1. Candidate_29.txt
Score: 77.82

=== FINAL RECOMMENDATIONS ===

Candidate_29.txt -> Hire
```

---

# 📓 Analysis Notebook

The project includes:

```text
analysis.ipynb
```

The notebook explains:

- Problem Statement
- System Design
- RAG Workflow
- LangGraph Architecture
- Candidate Ranking Logic
- Skill Gap Analysis
- Sample Execution
- Future Enhancements

---

# 🔮 Future Enhancements

Potential improvements include:

- Resume Parsing from PDF/DOCX
- LLM-Based Resume Summarization
- Recruiter Dashboard
- Interview Scheduling Automation
- Multi-Agent Architecture
- ATS Integration
- Advanced Ranking Models
- Real-Time Candidate Recommendation
- Explainable AI Candidate Evaluation

---

# 📚 Learning Outcomes

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Vector Search Systems
- Embedding Models
- LangGraph Agent Workflows
- Candidate Recommendation Systems
- Skill Gap Analysis
- Semantic Search
- AI-Powered Recruitment Automation

---

# 👨‍💻 Author

**Suraj Tapase**

Software Developer | AI Enthusiast | GenAI Learner