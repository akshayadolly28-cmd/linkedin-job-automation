import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
import os

load_dotenv("credentials.env")

msg = EmailMessage()

msg["Subject"] = "Application for Java Developer Position"
msg["From"] = os.getenv("GMAIL_EMAIL")
msg["To"] = "akshayadolly28@gmail.com"

msg.set_content(
    """Dear Recruiter,

I am interested in the Java Developer opportunity.

Please find my resume attached.

Thank you.
"""
)

with open("resume.pdf", "rb") as f:
    msg.add_attachment(
        f.read(),
        maintype="application",
        subtype="pdf",
        filename="resume.pdf"
    )

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(
        os.getenv("GMAIL_EMAIL"),
        os.getenv("GMAIL_APP_PASSWORD")
    )

    smtp.send_message(msg)

print("Email sent successfully!")