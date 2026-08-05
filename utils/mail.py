from flask_mail import Message
from app import mail


def send_otp_email(email, otp):

    msg = Message(
        subject="TechElite Email Verification OTP",
        recipients=[email]
    )

    msg.body = f"""

Welcome to TechElite Secure Authentication System.

Your One-Time Password (OTP) is:

{otp}

This OTP will expire in 5 minutes.

Do not share this OTP with anyone.

TechElite Security Team
"""

    mail.send(msg)