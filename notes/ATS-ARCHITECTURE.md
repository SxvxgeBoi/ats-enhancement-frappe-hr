# ATS Enhancement — Frappe HR Architecture

## Week 1 — Day 2

### Objective
Understand the existing Frappe HR Applicant Tracking System
architecture before implementing AI-powered enhancements.

### 1. Existing DocTypes

All four DocTypes belong to the HR module.

- Job Applicant
- Job Opening
- Interview
- Job Offer

All four are standard DocTypes (issingle = 0).

### 2. Relationships

#### Job Applicant
- job_title -> Job Opening (Link)
- designation -> Designation (Link)
- country -> Country (Link)
- source -> Job Applicant Source (Link)
- source_name -> Employee (Link)
- employee_referral -> Employee Referral (Link)
- currency -> Currency (Link)

#### Job Opening
- job_opening_template -> Job Opening Template (Link)
- designation -> Designation (Link)
- company -> Company (Link)
- department -> Department (Link)
- employment_type -> Employment Type (Link)
- location -> Branch (Link)
- staffing_plan -> Staffing Plan (Link)
- job_requisition -> Job Requisition (Link)
- currency -> Currency (Link)

#### Interview
- interview_type -> Interview Type (Link)
- job_applicant -> Job Applicant (Link)
- job_opening -> Job Opening (Link)
- designation -> Designation (Link)
- interview_details -> Interview Detail (Table)
- amended_from -> Interview (Link)

#### Job Offer
- job_applicant -> Job Applicant (Link)
- company -> Company (Link)
- department -> Department (Link)
- reports_to -> Employee (Link)
- designation -> Designation (Link)
- branch -> Branch (Link)
- employment_type -> Employment Type (Link)
- leave_policy -> Leave Policy (Link)
- leave_allocations -> Leave Policy Detail (Table)
- holiday_list -> Holiday List (Link)
- salary_structure -> Salary Structure (Link)
- grade -> Employee Grade (Link)
- currency -> Currency (Link)
- ctc_breakup -> Job Offer Component (Table)
- select_terms -> Terms and Conditions (Link)
- job_offer_term_template -> Job Offer Term Template (Link)
- offer_terms -> Job Offer Term (Table)
- offer_letter_print_format -> Print Format (Link)
- letter_head -> Letter Head (Link)
- amended_from -> Job Offer (Link)

### 3. Architecture Observations

- Job Opening represents the vacancy.
- Job Applicant links a candidate to a Job Opening.
- Interview links both the candidate and the vacancy.
- Job Offer links to the candidate and stores employment offer details.
- Link fields reference other DocTypes.
- Table fields contain child records.

### 4. Planned AI Integration

The Job Applicant DocType will be the primary integration
point for candidate-related AI enhancements.

Planned features:
- Bulk resume parsing.
- Automated skill extraction.
- AI-based candidate scoring.
- Candidate summaries.
- Automated shortlisting.

Future integrations will connect applicant data with
interview scheduling and AI-generated interview feedback.

### 5. Technical Note

The relationships above were retrieved from the installed
Frappe HR v16 DocType metadata using frappe.get_meta().

Only Link and Table relationships were inspected in this exercise.
