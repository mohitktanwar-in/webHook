from fastapi import FastAPI, Request
from publisher import publish_incoming_email
import re

app = FastAPI()

def extract_smtp_message_id(headers: str | None) -> str | None:
    if not headers:
        return None
    match = re.search(
        r"Message-ID:\s*(<[^>]+>)",
        headers,
        re.IGNORECASE
    )
    return match.group(1) if match else None

@app.post("/")
async def inbound_email(request: Request):
    form = await request.form()
    smtp_message_id = extract_smtp_message_id(form.get("headers"))

    # print("smtp_message_id:", smtp_message_id)
    # print("From:", form.get("from"))
    # print("To:", form.get("to"))
    # print("Subject:", form.get("subject"))
    # print("Body:", form.get("text"))

    payload = {
        "from": form.get("from"),
        "to": form.get("to"),
        "subject": form.get("subject"),
        "text": form.get("text"),
        "message_id": smtp_message_id,
        "raw_headers" : form.get("headers"),
    }

    publish_incoming_email(payload)

    return {"status": "accepted"}

