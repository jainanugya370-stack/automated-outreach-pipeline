import os
from dotenv import load_dotenv

load_dotenv()

OCEAN_API_KEY = os.getenv("OCEAN_API_KEY")
PROSPEO_API_KEY = os.getenv("pk_4e89df0e9664a3d574d795b9600b83bb55f7677d8650cb246365248b8d554050")
EAZYREACH_API_KEY = os.getenv("EAZYREACH_API_KEY")
BREVO_API_KEY = os.getenv("BREVO_API_KEY")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")