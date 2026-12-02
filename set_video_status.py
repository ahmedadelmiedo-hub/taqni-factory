import json, os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
creds = Credentials.from_authorized_user_info(json.loads(os.environ["YT_TOKEN_JSON"]))
yt = build("youtube", "v3", credentials=creds)
vid = os.environ["VIDEO_ID"]
if os.environ.get("ACTION") == "delete":
    yt.videos().delete(id=vid).execute()
    print("DELETED:", vid)
else:
    cur = yt.videos().list(part="snippet,status", id=vid).execute()["items"][0]
    cur["status"]["privacyStatus"] = os.environ.get("PRIVACY", "public")
    resp = yt.videos().update(part="snippet,status", body=cur).execute()
    print("SET:", resp["id"], resp["status"]["privacyStatus"])
