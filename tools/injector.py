import pyperclip
import keyboard
import time

last_paste_time = 0

class TextInjector:
    def __init__(self):
        self.processing_done = False

    def reset_processing(self):
        self.processing_done = False

    def paste(self, text):
        global last_paste_time
        current_time = time.time()
        if current_time - last_paste_time < 2.0:
            return
        last_paste_time = current_time

        if not text:
            print("⚠️ Nothing to paste.")
            return

        if self.processing_done:
            print("⚠️ Paste skipped (already processed).")
            return

        try:
            # Copy to clipboard
            pyperclip.copy(text)
            
            # Small delay to ensure clipboard is ready
            time.sleep(0.1)
            
            # Simulate paste
            keyboard.press_and_release('ctrl+v')
            
            self.processing_done = True
            time.sleep(0.3)
            print(f"✅ Pasted: \"{text}\"")
            
        except Exception as e:
            print(f"❌ Injector Error: {e}")
