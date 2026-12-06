# AI-Powered Knowledge Gap Detection and Personalized Learning System

## Overview

**AI-Powered Knowledge Gap Detection and Personalized Learning System** is an interactive Computer Science learning analytics application built with Python, Streamlit, and SQLite. It analyzes a student's assessment and practice performance to detect concept-level knowledge gaps, compute weighted mastery scores, and generate personalized study recommendations.

Instead of relying on an external LLM API, the application uses an **explainable local AI and recommendation engine**—making it fast, deterministic, transparent to explain during academic evaluations, and completely functional offline with zero API keys.

---

## Problem Statement

Traditional quiz and learning platforms often present only an overall score and give identical study material to every student, hiding specific conceptual weaknesses. A student may score 70% overall while still struggling fundamentally in topics like `Normalization` or `Loops`.

This project solves that problem by tracking performance at the **concept and difficulty level** and dynamically recommending what each student should study and practice next.

---

## Objectives

- Detect concept-level knowledge gaps from student answers over time
- Measure concept mastery using an explainable weighted scoring model
- Provide adaptive assessments that adjust difficulty based on performance
- Generate personalized, prioritized practice tests
- Recommend priority learning topics and next actions
- Track student learning progress across attempts and subjects
- Generate structured, personalized learning roadmaps

---

## Key Features

- Multi-subject Computer Science adaptive assessment across 8 subjects
- Adaptive quiz difficulty (`Easy`, `Medium`, `Hard`)
- Concept-level mastery tracking with clear `Not Assessed` separation
- Explainable knowledge gap detection with human-readable reasons
- Personalized practice tests (`Recommended for Me`, `Specific Concept`, `Mixed Practice`)
- Interactive Local AI Tutor (`Explain Concept`, `Give Example`, `Beginner Explanation`, `Common Mistakes`, `Practice Question`)
- Personalized learning roadmap (`Priority 1–3`, study tasks, estimated study time)
- Dynamic AI Learning Insights and AI Practice Insights
- Progress analytics with subject, concept, and over-time charts
- Automatic SQLite persistence across sessions
- Dark-mode Streamlit analytics dashboard

---

## Supported Subjects

- **Python Programming** (`Variables`, `Data Types`, `Operators`, `Conditions`, `Loops`, `Functions`, `Lists`, `Dictionaries`, `Exception Handling`, `OOP`)
- **Data Structures & Algorithms** (`Arrays`, `Linked Lists`, `Stacks`, `Queues`, `Searching`, `Sorting`, `Trees`, `Graphs`, `Time Complexity`)
- **DBMS** (`SQL`, `Keys`, `Normalization`, `Joins`, `Transactions`, `ACID Properties`, `Indexing`)
- **Object-Oriented Programming** (`Classes and Objects`, `Encapsulation`, `Inheritance`, `Polymorphism`, `Abstraction`)
- **Operating Systems** (`Processes`, `Threads`, `CPU Scheduling`, `Deadlocks`, `Memory Management`, `Virtual Memory`)
- **Computer Networks** (`OSI Model`, `TCP/IP`, `HTTP/HTTPS`, `DNS`, `IP Addressing`, `Routing`)
- **Machine Learning** (`Supervised Learning`, `Unsupervised Learning`, `Regression`, `Classification`, `Overfitting`, `Train/Test Split`, `Evaluation Metrics`)
- **Artificial Intelligence** (`Search Algorithms`, `Heuristics`, `Knowledge Representation`, `Expert Systems`, `NLP Basics`, `Neural Network Basics`)

---

## System Architecture

```text
Student
   ↓
Adaptive Assessment
   ↓
Question-Level Performance
   ↓
Concept Performance Analysis
   ↓
Knowledge Gap Detection Engine
   ↓
Mastery Score
   ↓
Personalization Engine
   ↓
┌─────────────────────────────┐
│ AI Tutor                    │
│ Personalized Practice       │
│ Learning Plan               │
│ Recommended Next Topic      │
└─────────────────────────────┘
   ↓
Progress Tracking
   ↓
SQLite Database
```

---

## How the AI System Works

This project uses an **explainable local AI and recommendation engine** rather than an external LLM API or trained deep-learning model. Every insight, tutoring response, practice selection, and study roadmap is derived transparently from:

- Quiz accuracy per concept
- Question difficulty (`Easy`, `Medium`, `Hard`)
- Historical concept performance across assessments and practice tests
- Recent attempt consistency and improvement trends
- A structured per-concept Computer Science knowledge base (`CONCEPT_KNOWLEDGE`)
- Rule-based diagnostic insights and priority scheduling

---

## Knowledge Gap Detection

For every **assessed** concept, the engine computes a composite **Knowledge Score (Mastery %)**:

```text
Mastery Score = (0.70 × Quiz Accuracy)
              + (0.20 × Difficulty Performance)
              + (0.10 × Improvement / Attempt Factor)
```

- **Difficulty Performance** weights correct answers by difficulty (`Easy = 1.0`, `Medium = 1.3`, `Hard = 1.6`).
- **Improvement / Attempt Factor** blends recent answer accuracy (last 2 attempts, 60%) with attempt confidence (`min(attempts / 3, 1.0)`, 40%).
- **Explainable Reasoning**: Each concept reports *why* it received its status (e.g., missed `Easy` vs. `Medium`/`Hard` questions).

### Mastery Classification Thresholds

- **Strong**: `75% – 100%`
- **Needs Practice**: `50% – 74.9%`
- **Knowledge Gap**: `0% – 49.9%`
- **Not Assessed**: `0` recorded attempts (kept separate so untested topics are never mislabeled as `0%` gaps)

---

## Adaptive Assessment

- Assessments start at **Medium** difficulty.
- **Correct answer** → steps target difficulty upward (`Easy → Medium → Hard`).
- **Incorrect answer** → steps target difficulty downward (`Hard → Medium → Easy`) to check foundational understanding.
- Questions are chosen without duplicates, preferring concepts in the selected subject that have not yet been asked during the current assessment.

---

## Personalized Practice Engine

The **Targeted Practice** module generates randomized `5` or `10` question tests across three modes:

- **Recommended for Me**: Prioritizes **70%** questions from `Knowledge Gaps`, **20%** from `Needs Practice`, and **10%** revision from `Strong` concepts (falling back to a balanced subject test if no prior history exists).
- **Specific Concept**: Focuses on a chosen concept (topping up from related concepts in the same subject if needed to reach 5 or 10 questions).
- **Mixed Practice**: Samples across different concepts in the selected subject(s).

Every submitted practice answer is persisted to SQLite, displays immediate feedback with explanations, generates a dynamic **AI Practice Insight**, and updates mastery across the Dashboard, Knowledge Gaps, Learning Plan, and Progress pages.

---

## AI Tutor

The local **AI Tutor** supports 5 interactive modes tailored to all 56 Computer Science concepts:

- **Explain Concept**: Returns `CONCEPT OVERVIEW`, `DETAILED EXPLANATION`, `EXAMPLE`, `CODE EXAMPLE` (when appropriate), `COMMON MISTAKE`, `EXAM TIP`, and `QUICK CHECK`.
- **Give Example**: Displays a focused code snippet or scenario trace with an analogy.
- **Explain Like I'm a Beginner**: Explains the topic in plain, jargon-free language.
- **Show Common Mistakes**: Highlights frequent misconceptions and how to avoid them.
- **Give Practice Question**: Serves an interactive MCQ with instant answer checking and explanation.

---

## Personalized Learning Plan

**Generate AI Learning Plan** inspects the student's actual stored assessment and practice records, selects the **2–3 weakest assessed concepts** (excluding `Not Assessed`), and creates **Your Personalized Learning Roadmap** with:

- Priority rank (`Priority 1–3`), Subject, Concept, and Current Mastery
- Why each concept was selected
- Specific study checklist items, recommended AI Tutor activity, and practice target
- Estimated total study time, recommended next assessment, and overall recommendation

---

## Dashboard

The **Dashboard** dynamically summarizes the active student's SQLite records:

- **Assessments Completed**, **Questions Attempted**, **Overall Mastery**, **Knowledge Gaps**, and **Strong Concepts**
- **AI Learning Insight** (cross-subject gap comparison or Easy-vs-Hard accuracy drop-off analysis)
- **Learning Performance Across Subjects** bar chart
- **Knowledge Gap Overview** (weakest and strongest assessed concepts with progress bars)
- **Recommended Next Step**

---

## Technology Stack

- **Python 3**
- **Streamlit** (frontend UI and interactive state management)
- **Pandas** (tabular analytics for charts)
- **SQLite (`sqlite3`)** (local relational persistence)

---

## Project Structure

```text
AI-Knowledge-Gap-Detection/
│
├── app.py              # Streamlit UI, adaptive assessment, tutor, practice, and analytics pages
├── ai.py               # Local AI engine, 75-MCQ CS bank, knowledge base, mastery & gap algorithms
├── database.py         # SQLite initialization, backward-compatible migrations, and query helpers
├── requirements.txt    # Minimal Python dependencies
├── README.md           # Project documentation
└── .gitignore          # Ignored cache, environment, OS, and local database artifacts
```

---

## Installation

```bash
git clone <repository-url>
cd AI-Knowledge-Gap-Detection
pip install -r requirements.txt
```

---

## Run the Application

```bash
streamlit run app.py
```

Open the local URL shown in the terminal (typically `http://localhost:8501`).

---

## Application Workflow

1. Enter student name in the sidebar.
2. Select a Computer Science subject (or `All Subjects`).
3. Take an adaptive assessment.
4. System records question-level outcomes and analyzes concept accuracy and difficulty.
5. Knowledge gaps, Needs Practice, Strong, and Not Assessed concepts are classified.
6. Student views **AI Learning Insight**, **Recommended Next Step**, and **AI Tutor** explanations.
7. Student generates a targeted practice test (`5` or `10` questions).
8. Practice results save to SQLite and immediately update concept mastery.
9. Personalized learning roadmap adapts to the latest weaknesses.
10. Progress charts track growth across subjects, concepts, and attempts over time.

---

## Database

The application automatically creates and migrates `learning_system.db` on startup with two tables:

- `quiz_attempts`: `id`, `student_name`, `subject`, `quiz_type`, `focus_concept`, `score`, `total_questions`, `percentage`, `weakest_concept`, `created_at`
- `question_responses`: `id`, `attempt_id`, `student_name`, `subject`, `concept`, `difficulty`, `is_correct`, `created_at`

---

## Future Improvements

- Optional LLM integration for open-ended conceptual explanations and free-text grading
- Semantic concept linking across prerequisite topics
- Expanded multi-hundred question bank with code-execution sandboxes
- Instructor / teacher analytics dashboard
- Student authentication and multi-user profiles
- Cloud deployment with PostgreSQL backend
- Machine-learning-based item response / difficulty prediction
- Course-specific syllabus customization
- Downloadable PDF/CSV progress reports

---

## Author

- **Author:** [Your Name]
- **Course / Project:** Final-Year Computer Science / GenAI Project
