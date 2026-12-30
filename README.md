# 🎯 AI Internship Copilot

**Know your eligibility. Understand your skill gaps.**

An AI-powered internship assessment application that helps engineering students evaluate their academic eligibility, identify skill gaps and make more informed internship application decisions.

## Problem Statement

Engineering students often manually compare their academic profiles and technical skills against internship job descriptions. This process can be time-consuming and uncertain.

AI Internship Copilot aims to simplify this decision-making process through structured, explainable assessments.

## Key Features

- Manual student profile entry
- PDF resume and job description uploads
- AI-powered structured information extraction
- Academic eligibility assessment
- Weighted skill coverage scoring
- Mandatory and preferred skill classification
- Human-in-the-loop skill clarification
- Dynamic recommendations
- Interactive results dashboard
- Input validation and graceful error handling

## System Architecture

```mermaid
flowchart TD
    A[Streamlit Frontend] --> B[Input Validation and PDF Extraction]
    B --> C[Gemini AI Extraction]
    C --> D[Structured Output Validation]
    D --> E[Academic Eligibility Engine]
    D --> F[Weighted Skill Scoring Engine]
    E --> G[Recommendation Engine]
    F --> G
    G --> H[Results Dashboard]
    H --> I[Human-in-the-Loop Clarification]
    I --> F
```

## Key Product Decisions

- Use LLMs for unstructured information extraction.
- Use deterministic Python logic for eligibility decisions and scoring.
- Treat missing skill evidence as unconfirmed rather than a confirmed gap.
- Separate academic eligibility from weighted skill coverage.
- Allow users to clarify skills without additional LLM calls.
- Use structured output schemas and validation guardrails.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| AI Model | Google Gemini |
| Data Format | JSON |
| PDF Processing | pypdf |
| API Testing | Postman |
| UI/UX Design | Figma |
| Product Documentation | Notion |

## Preliminary Evaluation Results

| Metric | Result |
|---|---:|
| Synthetic evaluation cases | 10 |
| End-to-end exact-match accuracy | 100% |
| Academic eligibility accuracy | 100% |
| Skill coverage exact-match accuracy | 100% |
| Eligibility precision | 100% |
| Eligibility recall | 100% |
| Average backend latency | 4.31 seconds |
| Functional acceptance tests | 8/8 passed |

These results represent an initial synthetic benchmark, not general real-world accuracy.

## Local Installation

1. Clone or download the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file using `.env.example` as a reference.
5. Add your Gemini API key.
6. Launch the application:

```bash
python -m streamlit run app.py
```

## Run AI Evaluation

```bash
python evaluate.py
```

The evaluation script generates a CSV report containing expected results, actual results, correctness and response latency.

Running the evaluation requires Gemini API access and consumes API quota.

## Current Limitations

- Small synthetic evaluation dataset.
- Limited semantic skill matching.
- Scanned PDFs requiring OCR are unsupported.
- Source-level evidence citations are not implemented.
- Hard timeout enforcement remains pending.
- Real-world user research and usability validation are pending.
- Submitted text is processed by a third-party AI service.

## Future Roadmap

- Expand the evaluation dataset to 100+ diverse cases.
- Conduct usability testing with engineering students.
- Improve semantic skill matching.
- Add source-level evidence and extraction confidence.
- Improve privacy and reliability controls.
- Measure actual time savings and user satisfaction.

## Disclaimer

This application is an informational decision-support tool. Weighted skill coverage does not represent the probability of internship selection. Final eligibility and hiring decisions belong to the employer.

## Project Status

Functional MVP V1 — Built as an AI Product Management portfolio project covering product definition, prototyping, AI integration, system design, evaluation and development.