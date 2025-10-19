import requests
import time
import webbrowser
from openai import OpenAI

client = OpenAI()

# Generate the text to feed into HeyGen
response = client.responses.create(
    model="gpt-5-nano",
    input="I don't understand, give me a short explanation for how n^0 = 1."
)

API_KEY = "NzRmMTI1YmFhMTQzNDI0YWE3NTFmODE4ODdlNmQzNmYtMTc1ODg0NDAwOA=="
GEN_URL = "https://api.heygen.com/v2/video/generate"

# 1. Send request to generate video
headers = {"X-Api-Key": API_KEY, "Content-Type": "application/json"}
data = {
    "video_inputs": [
        {
            "character": {
                "type": "avatar",
                "avatar_id": "Daisy-inskirt-20220818",
                "avatar_style": "normal"
            },
            "voice": {
                "type": "text",
                "input_text": f"{response.output_text}",
                "voice_id": "2d5b0e6cf36f460aa7fc47e3eee4ba54"
            },
            "background": {
                "type": "color",
                "value": "#008000"
            }
        }
    ],
    "dimension": {"width": 1280, "height": 720}
}

print("🎬 Sending request to HeyGen...")
resp = requests.post(GEN_URL, headers=headers, json=data)
resp_json = resp.json()

video_id = resp_json.get("data", {}).get("video_id")
if not video_id:
    raise Exception("❌ Failed to create video. Response:", resp_json)

print(f"✅ Video request created with ID: {video_id}")

# 2. Poll until video is finished
STATUS_URL = "https://api.heygen.com/v1/video_status.get"

while True:
    check = requests.get(
        STATUS_URL,
        headers={"X-Api-Key": API_KEY},
        params={"video_id": video_id}
    )
    check_json = check.json()

    status = check_json.get("data", {}).get("status")
    print("⏳ Status:", status)

    if status == "completed":
        video_url = check_json["data"]["video_url"]
        break
    elif status == "failed":
        raise Exception("❌ Video generation failed:", check_json)
    else:
        time.sleep(10)

# 3. Download the video
print(f"💾 Downloading video from: {video_url}")
video_data = requests.get(video_url)
with open("output.mp4", "wb") as f:
    f.write(video_data.content)

print("✅ Video saved as output.mp4")

# 4. Open the video automatically
webbrowser.open("output.mp4")
