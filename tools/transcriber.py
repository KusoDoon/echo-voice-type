import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class GroqTranscriber:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")
        
        # Initialize Groq client (official SDK)
        self.client = Groq(api_key=self.api_key)

    def transcribe(self, audio_path):
        if not audio_path or not os.path.exists(audio_path):
            print("❌ Transcriber Error: File not found")
            return None

        try:
            print(f"📤 Sending to Groq: {audio_path}")
            
            # Open and send file using official Groq SDK
            with open(audio_path, "rb") as file:
                transcription = self.client.audio.transcriptions.create(
                    file=(os.path.basename(audio_path), file.read()),
                    model="whisper-large-v3-turbo",
                    prompt="Transcribe exactly what is said. Do not add conversational filler. Add punctuation.",
                    response_format="json",
                    temperature=0.0
                )
                
                text = transcription.text.strip()
                print(f"📝 Transcription: {text}")
                return text
                
        except Exception as e:
            print(f"❌ Transcriber Exception: {e}")
            import traceback
            traceback.print_exc()
            return None
