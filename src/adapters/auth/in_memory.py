from typing import Optional


class InMemoryAPIKeyValidator:
    def __init__(self) -> None:
        self._keys = {
            "test-api-key": 1,
        }

    async def validate(self, api_key: str) -> Optional[int]:
        return self._keys.get(api_key)
