from app.adapters.oauth_client import OAuthClient
from app.config import ORANGE_TOKEN_URL, ORANGE_CLIENT_ID, ORANGE_CLIENT_SECRET

orange_oauth_client = OAuthClient(
    token_url=ORANGE_TOKEN_URL,
    client_id=ORANGE_CLIENT_ID,
    client_secret=ORANGE_CLIENT_SECRET,
    use_playground=True,
)
