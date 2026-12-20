from googleapiclient.discovery import build
from google_auth import get_credentials

creds = get_credentials()
gmail = build("gmail", "v1", credentials=creds)
profile = gmail.users().getProfile(userId="me").execute()
print(profile["emailAddress"])