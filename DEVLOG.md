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

### Repository Setup
- Connected the project repository to GitHub.
- Established `main` as the primary branch.
- Consolidated architecture documentation into the app repository.

### Upcoming Work
- Day 3: Add custom fields to Job Applicant.
- Day 4: Create ATS Dashboard Config DocType.
- Day 5: Review, test, document, and push Week 1 deliverables.
