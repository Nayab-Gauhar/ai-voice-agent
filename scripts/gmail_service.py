from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

BASE_DIR = Path(__file__).resolve().parents[1]

CREDENTIALS_FILE = BASE_DIR / "secrets" / "credentials.json"
TOKEN_FILE = BASE_DIR / "secrets" / "token.json"


def get_gmail_service():
    credentials = None

    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES,
        )

    if not credentials or not credentials.valid:
        refreshed = False
        if credentials and credentials.expired and credentials.refresh_token:
            try:
                credentials.refresh(Request())
                refreshed = True
            except Exception as e:
                print(f"Token refresh failed ({e}). Re-authenticating via browser...")

        if not refreshed:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE,
                SCOPES,
            )
            credentials = flow.run_local_server(port=0)

        TOKEN_FILE.write_text(credentials.to_json())

    return build(
        "gmail",
        "v1",
        credentials=credentials,
    )


service = get_gmail_service()

results = (
    service.users()
    .messages()
    .list(
        userId="me",
        maxResults=5,
    )
    .execute()
)

messages = results.get("messages", [])

print(f"Found {len(messages)} messages")

for message in messages:
    print(message["id"])