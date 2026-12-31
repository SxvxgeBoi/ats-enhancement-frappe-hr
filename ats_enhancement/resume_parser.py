import frappe


def queue_resume_parsing(doc, method=None):
    if not doc.resume_attachment:
        return

    if not doc.has_value_changed("resume_attachment"):
        return

    frappe.enqueue(
        "ats_enhancement.resume_parser.parse_resume",
        queue="default",
        applicant_name=doc.name,
    )


def parse_resume(applicant_name):
    frappe.logger("ats_enhancement").info(
        f"Resume parsing job started for {applicant_name}"
    )
