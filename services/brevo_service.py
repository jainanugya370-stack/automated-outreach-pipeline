import requests
from config.settings import BREVO_API_KEY
from config.settings import SENDER_EMAIL
from utils.helpers import retry

class BrevoService:

    def send_email(
            self,
            recipient_email,
            recipient_name,
            company_name
    ):

        url = "https://api.brevo.com/v3/smtp/email"

        headers = {
            "accept": "application/json",
            "api-key": BREVO_API_KEY,
            "content-type": "application/json"
        }

        subject = f"Quick idea for {company_name}"

        html = f"""
        <h2>Hi {recipient_name}</h2>

        <p>
        I came across {company_name} and thought there may be
        an opportunity to help your team automate parts of
        its outreach process.
        </p>

        <p>
        Would you be open to a brief conversation?
        </p>

        Regards
        """

        payload = {
            "sender": {
                "email": SENDER_EMAIL
            },
            "to": [
                {
                    "email": recipient_email
                }
            ],
            "subject": subject,
            "htmlContent": html
        }

        response = retry(
            lambda: requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=10
            )
        )

        return response.json()