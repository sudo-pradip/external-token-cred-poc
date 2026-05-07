import time
from azure.core.credentials import AccessToken


class ExternalTokenCredential:
    def __init__(self, token_url, user_id):
        self.token_url = token_url
        self.user_id = user_id

    def get_token(self, *scopes, **kwargs) -> AccessToken:
        token = f"fake-token-for-{self.user_id}-scope-{scopes[0]}"
        expires_on = int(time.time()) + 3600
        return AccessToken(token, expires_on)
