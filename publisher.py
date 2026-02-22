from google.cloud import pubsub_v1
import json
from datetime import datetime, timezone

PROJECT_ID = "ai-agents-483504"
TOPIC_ID = "incoming-emails"

_publisher = pubsub_v1.PublisherClient()
_topic_path = _publisher.topic_path(PROJECT_ID, TOPIC_ID)

def publish_incoming_email(payload: dict):
    print("📤 publishing to pubsub")
    message = {
        "event_type": "incoming_email",
        "received_at": datetime.now(timezone.utc).isoformat(),
        "message_id": payload.get("message_id"),  
        "from": payload.get("from"),
        "to": payload.get("to"),
        "subject": payload.get("subject"),
        "text": payload.get("text"),
        "raw_headers": payload.get("raw_headers"),
        }
    print(message)
    
    future = _publisher.publish(
        _topic_path,
        json.dumps(message).encode("utf-8"),
    )
    future.result(timeout=5)