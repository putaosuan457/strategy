# email.py
import os
import yagmail

#  发送器（transport）

def send_email(subject: str, contents: str):
    TO_EMAIL = ""
    FROM_EMAIL = ""
    app_password = os.getenv("FROM_APP_PASSWORD")

    if not app_password:
        raise RuntimeError("Missing FROM_APP_PASSWORD")

    yag = yagmail.SMTP(FROM_EMAIL, app_password)
    yag.send(
        to=TO_EMAIL,
        subject=subject,
        contents=contents
    )

