import requests
from config.settings import EAZYREACH_API_KEY
from utils.helpers import retry

class EazyreachService:

    def get_verified_email(self, linkedin_url):

        url = "YOUR_EAZYREACH_ENDPOINT"

        headers = {
            "Authorization": f"Bearer {EAZYREACH_API_KEY}"
        }

        payload = {
            "linkedin_url": linkedin_url
        }

        response = retry(
            lambda: requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=10
            )
        )

        response.raise_for_status()

        return response.json()