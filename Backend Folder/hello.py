import uuid
from supabase import create_client

SUPABASE_URL = "https://nhzjioqidbqtoqeqpydr.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im5oemppb3FpZGJxdG9xZXFweWRyIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2MDQ2MzI4NiwiZXhwIjoyMDc2MDM5Mjg2fQ.mmG78cWoR0F-DYcGwxaqEquLF3ldPNCJjoFqyns-2nY"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

data = {
    "session_id": str(uuid.uuid4()),  # ✅ Generate valid UUID
    "type": "explanation",
    "question": None,
    "response": "This is a test entry inserted manually from Python.",
    "video_url": "https://example.com/test.mp4"
}

response = supabase.table("conversations").insert(data).execute()
print(response)