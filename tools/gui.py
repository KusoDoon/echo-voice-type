import ctypes
import customtkinter as ctk
import threading
import time

class OverlayWindow:
    def __init__(self):
        self.root = None
        self.label = None
        
        # Start GUI in a separate thread because it has a blocking mainloop
        self.thread = threading.Thread(target=self._run_gui)
        self.thread.daemon = True
        self.thread.start()
        
        # Wait for initialization
        time.sleep(1)

    def _run_gui(self):
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        ctk.set_appearance_mode("Dark")
        self.root = ctk.CTk()
        
        # Window Config
        self.root.overrideredirect(True)  # Frameless
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 0.8)
        window_width = 200
        window_height = 60
        self.root.geometry(f"{window_width}x{window_height}+960+500")
        self.root.config(bg='black')
        
        # Center on screen (Dynamic)
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = screen_height - window_height - 120
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")

        # Content
        self.label = ctk.CTkLabel(self.root, text="🎙️ Ready", 
                                font=("Arial", 20),
                                text_color="white",
                                fg_color="transparent")
        self.label.pack(expand=True, fill='both')

        self.root.withdraw() # Start hidden
        self.root.mainloop()

    def show_recording(self):
        if self.root:
            self.root.after(0, lambda: self._update_ui("🔴 Recording...", "red"))
            self.root.after(0, self.root.deiconify)

    def show_processing(self):
        if self.root:
            self.root.after(0, lambda: self._update_ui("⏳ Processing...", "orange"))

    def hide(self):
        if self.root:
            self.root.after(0, self.root.withdraw)
            
    def _update_ui(self, text, color):
        self.label.configure(text=text, text_color=color)
        self.root.update()
