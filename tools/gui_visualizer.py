import ctypes
import customtkinter as ctk
import threading
import time
import random
import math

class BarVisualizer:
    """
    ElevenLabs-style audio visualizer for Python
    States: listening (recording), thinking (processing), hidden
    """
    def __init__(self):
        self.root = None
        self.canvas = None
        self.bars = []
        self.state = "hidden"
        self.bar_count = 15
        self.animation_running = False
        
        # Colors (ElevenLabs inspired)
        self.color_listening = "#10B981"  # Green for recording
        self.color_thinking = "#F59E0B"   # Amber for processing
        self.bg_color = "#FF00FF"
        
        # Start GUI in separate thread
        self.thread = threading.Thread(target=self._run_gui, daemon=True)
        self.thread.start()
        time.sleep(0.5)  # Wait for init

    def _run_gui(self):
        """Initialize the GUI window"""
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        ctk.set_appearance_mode("Dark")
        self.root = ctk.CTk()
        
        # Window config - small bar at bottom center
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 1.0)
        
        # Size and position - BOTTOM CENTER of screen
        width, height = 300, 80
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = screen_height - height - 120
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        self.root.configure(fg_color=self.bg_color)
        self.root.wm_attributes("-transparentcolor", self.bg_color)
        
        # Canvas for bars
        self.canvas = ctk.CTkCanvas(
            self.root,
            width=width,
            height=height,
            bg=self.bg_color,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)
        
        # Initialize bars
        self._init_bars()
        
        # Hide by default
        self.root.withdraw()
        
        # Start mainloop
        self.root.mainloop()

    def _init_bars(self):
        """Create bar rectangles on canvas"""
        canvas_width = 300
        canvas_height = 80
        bar_width = 8
        gap = 4
        total_width = (bar_width + gap) * self.bar_count - gap
        start_x = (canvas_width - total_width) // 2
        
        self.bars = []
        for i in range(self.bar_count):
            x = start_x + i * (bar_width + gap)
            # Start with minimum height
            bar = self.canvas.create_rectangle(
                x, canvas_height - 10,
                x + bar_width, canvas_height,
                fill=self.color_listening,
                outline=""
            )
            self.bars.append({
                'id': bar,
                'x': x,
                'width': bar_width,
                'target_height': 10,
                'current_height': 10
            })

    def show_listening(self):
        """Show visualizer in listening/recording state"""
        if self.root:
            self.state = "listening"
            self.root.after(0, self.root.deiconify)
            if not self.animation_running:
                self.animation_running = True
                threading.Thread(target=self._animate_listening, daemon=True).start()

    def show_thinking(self):
        """Show visualizer in thinking/processing state"""
        if self.root:
            self.state = "thinking"
            if not self.animation_running:
                self.animation_running = True
                threading.Thread(target=self._animate_thinking, daemon=True).start()

    def hide(self):
        """Hide visualizer"""
        if self.root:
            self.state = "hidden"
            self.animation_running = False
            self.root.after(0, self.root.withdraw)

    def _animate_listening(self):
        """
        Animate bars during recording - simulates audio levels
        Uses random + sine wave for organic feel
        """
        canvas_height = 80
        
        while self.state == "listening" and self.animation_running:
            for i, bar in enumerate(self.bars):
                # Simulate audio frequency bands with randomness + wave
                base_height = 15
                wave = math.sin(time.time() * 3 + i * 0.5) * 20
                random_factor = random.uniform(0.5, 1.5)
                target_height = base_height + abs(wave) * random_factor
                
                # Clamp height
                target_height = max(10, min(70, target_height))
                
                # Smooth transition
                current = bar['current_height']
                new_height = current + (target_height - current) * 0.2
                bar['current_height'] = new_height
                
                # Update bar on canvas
                x = bar['x']
                w = bar['width']
                if self.canvas:
                    try:
                        self.canvas.coords(
                            bar['id'],
                            x, canvas_height - new_height,
                            x + w, canvas_height
                        )
                        self.canvas.itemconfig(bar['id'], fill=self.color_listening)
                    except:
                        pass
            
            time.sleep(0.03)  # ~30fps

    def _animate_thinking(self):
        """
        Animate bars during processing - wave pattern
        """
        canvas_height = 80
        offset = 0
        
        while self.state == "thinking" and self.animation_running:
            for i, bar in enumerate(self.bars):
                # Traveling wave effect
                wave = math.sin(offset + i * 0.5) * 30
                target_height = 25 + abs(wave)
                
                # Smooth transition
                current = bar['current_height']
                new_height = current + (target_height - current) * 0.15
                bar['current_height'] = new_height
                
                # Update bar
                x = bar['x']
                w = bar['width']
                if self.canvas:
                    try:
                        self.canvas.coords(
                            bar['id'],
                            x, canvas_height - new_height,
                            x + w, canvas_height
                        )
                        self.canvas.itemconfig(bar['id'], fill=self.color_thinking)
                    except:
                        pass
            
            offset += 0.2
            time.sleep(0.05)  # ~20fps
