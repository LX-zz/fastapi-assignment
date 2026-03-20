from itsdangerous import URLSafeTimedSerializer, BadSignature
from app.config import settings
import time
from typing import Optional, Dict, Any

serializer = URLSafeTimedSerializer(settings.secret_key)

def create_session_token(user_id: str, timestamp: int = None):
    if timestamp is None:
        timestamp = int(time.time())
    token_data = f"{user_id}.{timestamp}"
    signature = serializer.dumps(token_data)
    return f"{user_id}.{timestamp}.{signature}"

def verify_session_token(session_token: str) -> Optional[Dict[str, Any]]:
    try:
        parts = session_token.split('.')
        if len(parts) != 3:
            return None
        user_id, timestamp_str, signature = parts
        token_data = f"{user_id}.{timestamp_str}"
        expected_signature = serializer.dumps(token_data)
        if signature != expected_signature:
            return None
        timestamp = int(timestamp_str)
        current_time = int(time.time())
        time_diff = current_time - timestamp
        if time_diff > settings.session_max_age:
            return None
        return {"user_id": user_id, "timestamp": timestamp, "time_diff": time_diff}
    except:
        return None
