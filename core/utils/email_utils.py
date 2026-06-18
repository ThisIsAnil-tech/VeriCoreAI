import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
from typing import List, Optional
from core.utils.logger import log

class EmailUtils:
    """
    Utility for sending test reports and parsing mock emails (e.g. for registration tokens).
    """
    @staticmethod
    def send_report_email(
        smtp_host: str,
        smtp_port: int,
        sender_email: str,
        sender_password: str,
        receiver_emails: List[str],
        subject: str,
        body: str,
        attachment_path: Optional[str] = None
    ) -> bool:
        """Sends an email with optional attachments using standard SMTP."""
        if not smtp_host or not sender_email:
            log.warning("SMTP configuration is incomplete. Skipping email dispatch.")
            return False

        try:
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = ", ".join(receiver_emails)
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'html'))

            if attachment_path and os.path.exists(attachment_path):
                filename = os.path.basename(attachment_path)
                with open(attachment_path, "rb") as f:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(f.read())
                encoders.encode_base64(part)
                part.add_header(
                    "Content-Disposition",
                    f"attachment; filename= {filename}"
                )
                msg.attach(part)

            server = smtplib.SMTP(smtp_host, smtp_port)
            server.starttls()
            server.login(sender_email, sender_password)
            text = msg.as_string()
            server.sendmail(sender_email, receiver_emails, text)
            server.quit()
            log.info("Email report successfully dispatched.")
            return True
        except Exception as e:
            log.error(f"Failed to dispatch email: {e}")
            return False

    @staticmethod
    def fetch_verification_otp(email_address: str) -> str:
        """
        Mock method simulating verification email polling (IMAP).
        Returns a mock OTP code for registration flows.
        """
        log.info(f"Simulating checking inbox for: {email_address}")
        # In a real framework, you could query IMAP library, but for mock demo, return static OTP
        return "123456"
