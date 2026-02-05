import base64
import hashlib
import hmac
import json
import os
import time

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 120_000)
    return f"{salt.hex()}:{digest.hex()}"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    salt_hex, digest_hex = hashed_password.split(":", 1)
    salt = bytes.fromhex(salt_hex)
    expected = bytes.fromhex(digest_hex)
    actual = hashlib.pbkdf2_hmac("sha256", plain_password.encode("utf-8"), salt, 120_000)
    return hmac.compare_digest(actual, expected)


def create_access_token(subject: str, expires_minutes: int = 60) -> str:
    payload = {"sub": subject, "exp": int(time.time()) + expires_minutes * 60}
    encoded_payload = base64.urlsafe_b64encode(json.dumps(payload).encode("utf-8")).decode("utf-8")
    signature = hmac.new(JWT_SECRET.encode("utf-8"), encoded_payload.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{encoded_payload}.{signature}"


def decode_access_token(token: str) -> dict:
    encoded_payload, signature = token.split(".", 1)
    expected_signature = hmac.new(JWT_SECRET.encode("utf-8"), encoded_payload.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_signature, signature):
        raise ValueError("Invalid token signature")
    payload = json.loads(base64.urlsafe_b64decode(encoded_payload.encode("utf-8")).decode("utf-8"))
    if payload["exp"] < int(time.time()):
        raise ValueError("Token expired")
    return payload
