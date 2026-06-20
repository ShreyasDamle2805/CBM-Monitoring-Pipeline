import smtplib
import os

from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("SMTP_EMAIL")
PASSWORD = os.getenv("SMTP_PASSWORD")
TO_EMAIL = os.getenv("TO_EMAIL")


def send_alert(subject, body):

    try:

        message = f"""Subject: {subject}

{body}
"""

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            EMAIL,
            PASSWORD
        )

        server.sendmail(
            EMAIL,
            TO_EMAIL,
            message
        )

        server.quit()

        print("EMAIL SENT")

    except Exception as e:

        print("EMAIL ERROR:", e)