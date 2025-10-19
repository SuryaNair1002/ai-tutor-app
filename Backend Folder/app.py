# app.py
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import uuid
import pdfplumber
from openai import OpenAI
import requests
import time
import traceback
import re
from supabase import create_client, Client
from dotenv import load_dotenv
load_dotenv()  # Load .env values into environment

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
print(f"📦 Connected to Supabase project: {SUPABASE_URL}")

conversation_history = []

import uuid

def save_to_supabase(data):
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")

    # Ensure session_id is a valid UUID
    if "session_id" not in data or not data["session_id"]:
        data["session_id"] = str(uuid.uuid4())
    else:
        try:
            uuid.UUID(str(data["session_id"]))  # validate format
        except ValueError:
            data["session_id"] = str(uuid.uuid4())

    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=minimal"
    }

    try:
        # Make sure to include '/rest/v1/conversations'
        response = requests.post(f"{SUPABASE_URL}/rest/v1/conversations", headers=headers, json=data)
        if response.status_code not in (200, 201):
            print("❌ Failed to save to Supabase:", response.text)
        else:
            print("✅ Saved to Supabase successfully")
    except Exception as e:
        print("❌ Exception while saving to Supabase:", e)


app = Flask(__name__, static_folder="static")
CORS(app)  # allow cross-origin from your frontend during dev


def read_pdf_and_explain_local(file_path):
    try:
        client = OpenAI()
        all_text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text() or ""
                all_text += page_text + "\n"

        if not all_text.strip():
            raise ValueError("PDF has no readable text.")

        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are a tutor who explains content clearly and intuitively."},
                {"role": "user", "content": f'''Briefly overview this in 1 sentence: \n\n{all_text}'''}
            ]
        )
        explanation = response.choices[0].message.content
        return explanation

    except Exception as e:
        print(traceback.format_exc())
        print("❌ Error in read_pdf_and_explain_local:", e)
        return "Error generating explanation from PDF."


def generate_heygen_video_from_text(text):
    try:
        import datetime
        start_time = time.time()
        API_KEY = "MzY5MDMyNmNjZGQyNGJiMTljYTEwNWZmOWEzOGEzNGMtMTc2MDE1Mzg5OA=="
        GEN_URL = "https://api.heygen.com/v2/video/generate"
        STATUS_URL = "https://api.heygen.com/v1/video_status.get"

        # --- Clean text ---
        text = re.sub(r'\s+', ' ', text).strip()[:900]

        headers = {
            "X-Api-Key": API_KEY,
            "Content-Type": "application/json"
        }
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
                        "input_text": text,
                        "voice_id": "2d5b0e6cf36f460aa7fc47e3eee4ba54"
                    },
                    "background": {"type": "color", "value": "#008000"}
                }
            ],
            "dimension": {"width": 1280, "height": 720}
        }

        print("🎬 Sending request to HeyGen...")
        resp = requests.post(GEN_URL, headers=headers, json=data, timeout=30)
        print("🧾 HeyGen raw response:", resp.text)

        if resp.status_code != 200:
            print(f"❌ Bad Request ({resp.status_code}):", resp.text)
            return None

        video_id = resp.json().get("data", {}).get("video_id")
        if not video_id:
            print("❌ No video_id returned.")
            return None

        print(f"✅ Video request accepted (ID: {video_id})")

        # 🔁 Poll automatically
        for attempt in range(1, 40):  # roughly 6–7 minutes max
            check = requests.get(STATUS_URL, headers=headers, params={"video_id": video_id})
            try:
                status_data = check.json()
            except Exception:
                print(f"⚠️ Non-JSON response (try {attempt}) → {check.text}")
                time.sleep(10)
                continue

            status = status_data.get("data", {}).get("status")
            video_url = status_data.get("data", {}).get("video_url")
            print(f"⏳ {datetime.datetime.now().strftime('%H:%M:%S')} → {status}")

            if status == "completed" and video_url:
                total = round(time.time() - start_time, 2)
                print(f"✅ Video ready after {total}s → {video_url}")
                return video_url
            elif status == "failed":
                print("❌ HeyGen failed:", status_data)
                return None

            time.sleep(10)

        print("❌ Timeout waiting for HeyGen video.")
        return None

    except Exception as e:
        print("❌ Error in generate_heygen_video_from_text:", e)
        print(traceback.format_exc())
        return None


# =============================================================================


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.route("/api/upload_pdf", methods=["POST"])
def upload_pdf():
    global conversation_history
    conversation_history = []  # reset memory for new session
    try:
        if "pdf" not in request.files:
            print(traceback.format_exc())
            return jsonify({"error": "No pdf file provided"}), 400

        pdf_file = request.files["pdf"]
        filename = f"{uuid.uuid4().hex}_{pdf_file.filename}"
        save_path = os.path.join(UPLOAD_DIR, filename)
        pdf_file.save(save_path)

        # --- Generate explanation from PDF ---
        explanation_text = read_pdf_and_explain_local(save_path)
        if "Error generating" in explanation_text:
            print(traceback.format_exc())
            return jsonify({"error": "Failed to generate explanation"}), 500

        # --- Generate video from HeyGen ---
        video_url = generate_heygen_video_from_text(explanation_text)
        if not video_url:
            print(traceback.format_exc())
            return jsonify({"error": "HeyGen failed to return video URL"}), 500

        # --- Create a new session ID for this conversation ---
        session_id = str(uuid.uuid4())

        # --- Save the initial explanation to Supabase ---
        save_to_supabase({
            "session_id": session_id,
            "type": "explanation",
            "question": None,
            "response": explanation_text,
            "video_url": video_url
        })

        # --- Return session_id to frontend so it can continue the conversation ---
        return jsonify({
            "explanation": explanation_text,
            "videoUrl": video_url,
            "session_id": session_id
        }), 200

    except Exception as e:
        print("❌ Error in /api/upload_pdf:", e)
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


@app.route("/api/ask_question", methods=["POST"])
def ask_question():
    try:
        payload = request.get_json(force=True)
        question = payload.get("question", "").strip()
        session_id = payload.get("session_id", "").strip()

        if not question:
            return jsonify({"error": "No question provided"}), 400
        if not session_id:
            return jsonify({"error": "No session_id provided"}), 400

        client = OpenAI()

        # ✅ Fetch all previous messages for this session
        past_messages = []
        res = supabase.table("conversations").select("type, question, response").eq("session_id", session_id).execute()
        for row in res.data or []:
            if row["type"] == "question" and row["question"]:
                past_messages.append({"role": "user", "content": row["question"]})
            elif row["response"]:
                past_messages.append({"role": "assistant", "content": row["response"]})

        # Add the new question
        past_messages.append({"role": "user", "content": question})

        # 🧠 Ask GPT with all prior context
        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are a helpful tutor who remembers the previous conversation."},
                *past_messages
            ]
        )

        answer_text = response.choices[0].message.content

        # 🎥 Generate video
        video_url = generate_heygen_video_from_text(answer_text)
        if not video_url:
            return jsonify({"error": "HeyGen failed during answer generation"}), 500

        # 💾 Save new Q&A to Supabase
        supabase.table("conversations").insert({
            "session_id": session_id,
            "type": "question",
            "question": question,
            "response": answer_text,
            "video_url": video_url
        }).execute()

        return jsonify({"answer_text": answer_text, "videoUrl": video_url}), 200

    except Exception as e:
        print("❌ Error in /api/ask_question:", e)
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


@app.route("/api/generate_video", methods=["POST"])
def generate_video():
    try:
        payload = request.get_json(force=True)
        text = payload.get("text", "").strip()
        if not text:
            print(traceback.format_exc())
            return jsonify({"error": "No text provided"}), 400

        video_url = generate_heygen_video_from_text(text)
        if not video_url:
            print(traceback.format_exc())
            return jsonify({"error": "HeyGen failed to generate video"}), 500

        return jsonify({"videoUrl": video_url}), 200

    except Exception as e:
        print("❌ Error in /api/generate_video:", e)
        print(traceback.format_exc())
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    # dev server
    app.run(host="0.0.0.0", port=5000, debug=True)
