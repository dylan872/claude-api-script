import base64
from email.message import EmailMessage
from googleapiclient.discovery import build
from google_auth import get_credentials

creds = get_credentials()
gmail = build("gmail", "v1", credentials=creds)
docs = build("docs", "v1", credentials=creds)
drive = build("drive", "v3", credentials=creds)


def _extract_text(payload):
    if payload.get("mimeType") == "text/plain" and payload["body"].get("data"):
        return base64.urlsafe_b64decode(payload["body"]["data"]).decode("utf-8", errors="replace")
    for part in payload.get("parts", []):
        text = _extract_text(part)
        if text:
            return text
    return ""


def search_emails(query, max_results=5):
    result = gmail.users().messages().list(
        userId="me", q=query, maxResults=max_results
    ).execute()
    out = []
    for m in result.get("messages", []):
        msg = gmail.users().messages().get(
            userId="me", id=m["id"], format="metadata",
            metadataHeaders=["From", "Subject", "Date"],
        ).execute()
        h = {x["name"]: x["value"] for x in msg["payload"]["headers"]}
        out.append({"id": m["id"], "from": h.get("From"), "subject": h.get("Subject"),
                    "date": h.get("Date"), "snippet": msg.get("snippet")})
    return out


def read_email(message_id):
    msg = gmail.users().messages().get(userId="me", id=message_id, format="full").execute()
    return _extract_text(msg["payload"])[:5000]


def _build_raw(to, subject, body):
    msg = EmailMessage()
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)
    return base64.urlsafe_b64encode(msg.as_bytes()).decode()


def create_draft(to, subject, body):
    raw = _build_raw(to, subject, body)
    d = gmail.users().drafts().create(userId="me", body={"message": {"raw": raw}}).execute()
    return {"status": "draft saved in Gmail", "draft_id": d["id"]}


def send_email(to, subject, body):
    print(f"\n--- SEND REQUEST ---\nTo: {to}\nSubject: {subject}\n\n{body}\n--------------------")
    if input("Send this email? (y/n): ").strip().lower() != "y":
        return {"status": "cancelled by user"}
    raw = _build_raw(to, subject, body)
    gmail.users().messages().send(userId="me", body={"raw": raw}).execute()
    return {"status": "sent"}


def find_docs(name):
    safe = name.replace("'", "\\'")
    r = drive.files().list(
        q=f"name contains '{safe}' and mimeType='application/vnd.google-apps.document' and trashed=false",
        pageSize=5, fields="files(id,name,modifiedTime)",
    ).execute()
    return r.get("files", [])


def read_doc(document_id):
    doc = docs.documents().get(documentId=document_id).execute()
    text = ""
    for el in doc["body"]["content"]:
        for pe in el.get("paragraph", {}).get("elements", []):
            text += pe.get("textRun", {}).get("content", "")
    return text[:10000]


def create_doc(title, text):
    doc = docs.documents().create(body={"title": title}).execute()
    docs.documents().batchUpdate(
        documentId=doc["documentId"],
        body={"requests": [{"insertText": {"location": {"index": 1}, "text": text}}]},
    ).execute()
    return {"url": f"https://docs.google.com/document/d/{doc['documentId']}/edit"}

