import os
import requests
import wave
import struct
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
URL = "https://api.groq.com/openai/v1/audio/transcriptions"

def create_dummy_wav(filename="dummy.wav"):
    # Generate 1 second of silence
    with wave.open(filename, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(16000)
        f.writeframes(b'\x00\x00' * 16000)

def test_connection():
    if not API_KEY:
        print("❌ Error: GROQ_API_KEY not found in .env")
        return

    create_dummy_wav(".tmp/test_audio.wav")
    
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }
    
    files = {
        "file": ("test_audio.wav", open(".tmp/test_audio.wav", "rb")),
        "model": (None, "whisper-large-v3"),
        "temperature": (None, "0.0"), 
        "response_format": (None, "json")
    }

    try:
        print("📡 Sending Audio Handshake to Groq (Whisper)...")
        response = requests.post(URL, headers=headers, files=files)
        
        if response.status_code == 200:
            print("✅ Success! Groq Whisper Connected.")
            print(f"Response: {response.json()}")
        else:
            print(f"❌ Failed. Status: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
    finally:
        if os.path.exists(".tmp/test_audio.wav"):
            os.remove(".tmp/test_audio.wav")

if __name__ == "__main__":
    test_connection()
