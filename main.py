import sys
import time
import os
import wave
import threading
import keyboard
import pystray
from PIL import Image, ImageDraw
from tools.recorder import AudioRecorder
from tools.transcriber import GroqTranscriber
from tools.injector import TextInjector
from tools.gui_visualizer import BarVisualizer

# Configuration
TRIGGER_KEY = 'f8'
MIN_RECORDING_DURATION = 0.5  # Minimum seconds to record
MIN_AUDIO_BYTES = 1024

def validate_audio_file(audio_path):
    if not audio_path or not os.path.exists(audio_path):
        print("❌ Audio file missing.")
        return False

    file_size = os.path.getsize(audio_path)
    print(f"📊 File size: {file_size} bytes")
    if file_size < MIN_AUDIO_BYTES:
        print("❌ Audio file too small. Skipping transcription.")
        return False

    try:
        with wave.open(audio_path, 'rb') as wf:
            frames = wf.getnframes()
            rate = wf.getframerate()
            duration = frames / float(rate) if rate else 0
            print(f"📊 WAV frames: {frames}")
            print(f"📊 WAV duration: {duration:.2f}s")
            if frames <= 0 or duration <= 0:
                print("❌ WAV has no audio frames.")
                return False
    except Exception as e:
        print(f"❌ WAV validation failed: {e}")
        return False

    return True

def _create_tray_image(size=64):
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    margin = size // 8
    draw.ellipse(
        (margin, margin, size - margin, size - margin),
        fill=(16, 185, 129, 255)
    )
    return image

def setup_tray():
    def _quit(icon, item):
        icon.stop()
        os._exit(0)

    icon = pystray.Icon(
        "Echo",
        _create_tray_image(),
        "Echo Voice Type",
        menu=pystray.Menu(pystray.MenuItem("Quit", _quit))
    )
    icon.run()

def main():
    print("🎤 Echo - Your voice, instantly typed")
    print(f"👉 Hold {TRIGGER_KEY.upper()} for at least 0.5s to record\n")
    
    # Initialize Tools
    recorder = AudioRecorder(output_dir=".tmp")
    transcriber = GroqTranscriber()
    injector = TextInjector()
    gui = BarVisualizer()

    tray_thread = threading.Thread(target=setup_tray, daemon=True)
    tray_thread.start()
    
    # State
    was_pressed = False
    press_start_time = None
    
    print("✅ Ready!\n")
    
    try:
        while True:
            is_pressed = keyboard.is_pressed(TRIGGER_KEY)
            
            # PRESS DETECTED
            if is_pressed and not was_pressed:
                print("🔽 F8 PRESSED - Recording...")
                injector.reset_processing()
                gui.show_listening()
                recorder.reset()
                recorder.start()
                press_start_time = time.time()
                was_pressed = True
            
            # RELEASE DETECTED
            elif not is_pressed and was_pressed:
                # Calculate duration
                duration = time.time() - press_start_time if press_start_time else 0
                
                print(f"🔼 F8 RELEASED (held for {duration:.2f}s)")
                
                # Check minimum duration
                if duration < MIN_RECORDING_DURATION:
                    print(f"⚠️ Too short! Hold for at least {MIN_RECORDING_DURATION}s")
                    recorder.stop()  # Stop but don't process
                    gui.hide()
                    was_pressed = False
                    press_start_time = None
                    continue
                
                # Stop recording
                audio_path = recorder.stop()
                gui.show_thinking()
                
                if validate_audio_file(audio_path):
                    # Transcribe
                    text = transcriber.transcribe(audio_path)
                    
                    if text:
                        # Paste
                        injector.paste(text)
                    
                    # Cleanup
                    if audio_path and os.path.exists(audio_path):
                        try:
                            time.sleep(0.2)
                            os.remove(audio_path)
                        except Exception:
                            pass
                
                gui.hide()
                print("✅ Ready\n")
                was_pressed = False
                press_start_time = None
            
            time.sleep(0.05)
            
    except KeyboardInterrupt:
        print("\n👋 Exiting...")
        recorder.terminate()
        os._exit(0)

if __name__ == "__main__":
    main()
