# Development Log

## Week 1 — Foundation

### Day 1: Frappe Environment Setup
- Installed WSL2 with Ubuntu.
- Set up Frappe Bench v16.
- Installed ERPNext and Frappe HRMS.
- Created the `ats.localhost` development site.
- Created and installed the `ats_enhancement` custom app.
- Verified installed applications and accessed Frappe Desk.

### Day 2: Frappe HR ATS Architecture
- Inspected standard recruitment DocTypes using `frappe.get_meta()`.
- Identified Job Applicant, Job Opening, Interview, and Job Offer.
- Inspected Link and Table fields to understand relationships.
- Documented findings in `notes/ATS-ARCHITECTURE.md`.

### Day 3: Job Applicant AI Enrichment Fields
- Added AI Score, AI Summary, Source Channel, and Skills Extracted fields.
- Created the ATS Extracted Skill child DocType.
- Exported Job Applicant custom fields as fixtures.
- Verified the fields on the Job Applicant form.
- Committed and pushed the implementation to GitHub.

### Day 4: ATS Dashboard Config
- Created the ATS Dashboard Config DocType.
- Configured automatic naming using Configuration Name.
- Added hiring stages and scoring weight fields.
- Added auto-rejection threshold and enable/disable setting.
- Created two test configurations: Standard Hiring and Skills Focused.
- Generated, committed, and pushed the DocType app files.
- Verified both test configurations in the database.

### Repository Setup
- Connected the project repository to GitHub.
- Established `main` as the primary branch.
- Consolidated architecture documentation into the app repository.
- Configured persistent GitHub CLI authentication in WSL.

### Day 5: Week 1 Review and Validation
- Verified both ATS Dashboard Config test records in the database.
- Verified all four Job Applicant AI enrichment fields.
- Verified ATS Extracted Skill is a child DocType.
- Ran the site migration to validate the app schema and fixtures.
- Confirmed the GitHub repository is synchronized with the local main branch.

### Week 1 Status
- Foundation setup, architecture inspection, custom fields, and dashboard configuration completed.
