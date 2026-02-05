import json
import os
from urllib import request, error


class AIClient:
    def __init__(self) -> None:
        self.base_url = os.getenv("AI_SERVICE_URL", "http://localhost:8010")

    def explain(self, prompt: str, answer: str) -> str:
        payload = json.dumps({"prompt": prompt, "answer": answer}).encode("utf-8")
        req = request.Request(
            f"{self.base_url}/explain",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=3) as response:
                body = json.loads(response.read().decode("utf-8"))
                return body.get("explanation", "No explanation returned")
        except (error.URLError, TimeoutError, ValueError):
            return "Detailed explanation is currently unavailable from AI service, fallback explanation applied."


ai_client = AIClient()
