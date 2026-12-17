import os
import httpx

class DahlProvider:
    """Minimal OpenAI-compatible chat-completions adapter; validate against Dahl before production use."""
    def __init__(self):
        self.api_key = os.environ["DAHL_API_KEY"]
        self.base_url = os.getenv("DAHL_BASE_URL", "https://inference.dahl.global/v1").rstrip("/")
        self.model = os.environ["DAHL_MODEL"]

    async def decide(self, messages: list[dict], tools: list[dict]) -> dict:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                f"{self.base_url}/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={"model": self.model, "messages": messages, "tools": tools, "tool_choice": "auto"},
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]
