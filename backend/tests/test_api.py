import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

from app.core.security import hash_password
from app.main import app
from app.repositories.in_memory import store


def _wait_for_port(host: str, port: int, timeout: float = 5.0) -> None:
    start = time.time()
    while time.time() - start < timeout:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.3)
            if sock.connect_ex((host, port)) == 0:
                return
        time.sleep(0.1)
    raise TimeoutError(f"Port {port} did not open in time")


def test_register_login_and_profile_flow() -> None:
    token = app.register(" NEW@TEST.COM ", "Password1!").access_token
    me = app.me(token)
    assert me["email"] == "new@test.com"
    assert "password_hash" not in me


def test_adaptive_quiz_progression() -> None:
    token = app.register("adaptive@test.com", "Password1!").access_token
    question = app.quiz_start(token, "Network Security")
    answer = app.quiz_answer(token, question.id, 1)
    assert answer.next_difficulty >= 1


def test_admin_can_add_domain() -> None:
    admin = store.create_user("admin@test.com", hash_password("AdminPass1!"), role="admin")
    token = app.login(admin.email, "AdminPass1!").access_token
    response = app.add_domain(token, "GATE")
    assert response["domain"] == "GATE"


def test_subscription_validation_and_invalid_answer_index() -> None:
    token = app.register("sub@test.com", "Password1!").access_token

    with pytest.raises(ValueError, match="Invalid subscription tier"):
        app.update_subscription(token, "enterprise")

    question = app.quiz_start(token, "Network Security")
    with pytest.raises(ValueError, match="Invalid answer option"):
        app.quiz_answer(token, question.id, 999)


def test_end_to_end_application_flow_with_ai_service() -> None:
    service_root = Path(__file__).resolve().parents[2] / "services" / "ai-gemini"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(service_root)
    process = subprocess.Popen(
        [sys.executable, "-m", "app.main"],
        cwd=service_root,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        _wait_for_port("127.0.0.1", 8010)
        token = app.register("e2e@test.com", "Password1!").access_token
        question = app.quiz_start(token, "Network Security")
        result = app.quiz_answer(token, question.id, 1)
        assert "AI Insight" in result.explanation
        assert result.level >= 1
    finally:
        process.terminate()
        process.wait(timeout=5)
