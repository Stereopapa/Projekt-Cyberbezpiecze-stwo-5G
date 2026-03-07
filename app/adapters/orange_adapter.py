#przykladowy adapter CAMARA
import requests
from app.adapters.camara_auth import orange_oauth_client

class OrangeAdapter:
    
    BASE_URL = "https://api.orange.com/camara"

    def get_sim_swap(self, phone_number: str):

        token = orange_oauth_client.get_token()

        headers = {
            "Authorization": f"Bearer {token}"
        }

        response = requests.get(
            f"{self.BASE_URL}/sims-swap",
            headers=headers,
            params={"phoneNumber": phone_number},
            timeout = 5
        )

        return response.json()