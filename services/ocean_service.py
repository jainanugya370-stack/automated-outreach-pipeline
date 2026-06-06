import requests
from config.settings import OCEAN_API_KEY
from utils.helpers import retry

class OceanService:

    def get_similar_companies(self, domain):

        url = "YOUR_OCEAN_ENDPOINT"

        headers = {
            "Authorization": f"Bearer {OCEAN_API_KEY}"
        }

        payload = {
            "domain": domain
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

        data = response.json()

        domains = []

        for company in data.get("companies", []):
            domains.append(company["domain"])

        return domains