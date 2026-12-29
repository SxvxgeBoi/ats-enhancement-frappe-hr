# ATS Enhancement — Frappe HR

An AI-powered Applicant Tracking System (ATS) enhancement for Frappe HR.

This project aims to extend the existing Frappe HR recruitment workflow with intelligent automation and AI-assisted candidate evaluation.

## Project Overview

The project follows a 12-week development roadmap.

| Phase | Timeline | Focus |
|---|---|---|
| Foundation | Weeks 1–3 | Environment setup, architecture, baseline |
| Core Implementation | Weeks 4–6 | Primary ATS enhancements |
| Advanced Features | Weeks 7–9 | AI integrations, automation, testing |
| Optimisation | Weeks 10–11 | Performance, documentation, review |
| Final Submission | Week 12 | Demo and presentation |

## Planned Features

- Bulk resume parsing
- Automated candidate shortlisting
- AI-based candidate scoring and summaries
- Interview scheduling enhancements
- Groq-powered interview feedback generation

## Technology Stack

- Frappe Framework v16
- Frappe HRMS v16
- ERPNext v16
- Python
- JavaScript
- MariaDB
- Redis
- Groq API (planned integration)

## Installation

From your Frappe Bench directory:

```bash
bench get-app https://github.com/SxvxgeBoi/ats-enhancement-frappe-hr.git --branch main
bench --site your-site-name install-app ats_enhancement
