import requests
from config.settings import PROSPEO_API_KEY
from utils.helpers import retry

class ProspeoService:

    def find_decision_makers(self, domain):

        url = "pk_4e89df0e9664a3d574d795b9600b83bb55f7677d8650cb246365248b8d554050"

        headers = {
            "X-KEY": PROSPEO_API_KEY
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

        return response.json()