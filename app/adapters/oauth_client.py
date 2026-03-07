import requests
import time
from typing import Optional

class OAuthClient:
    def __init__(self, token_url: str, client_id: str, client_secret: str):
        self.token_url = token_url
        self.client_id = client_id
        self.client_secret = client_secret

        self.access_token: Optional[str] = None
        self.token_expiry: float = 0
    def get_token(self):
        if self.access_token and time.time() < self.token_expiry:
            return self.access_token
        
        return self.refresh_token()

    def refresh_token(self):
        payload = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }

        headers = {
            "Content-Type": "application/x-www-form-urlencoded"
        }

        response = requests.post(
            self.token_url, 
            data=payload,
            headers = headers,
            timeout = 5
        )

        if response.status_code != 200:
            raise Exception(f"OAuth token error: {response.text}")
        
        data = response.json()

        self.access_token = data["access_token"]

        expires_in = data.get("expires_in", 3600)

        self.token_expiry = time.time() + expires_in - 60

        return self.access_token