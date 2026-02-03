import pyaudio
import wave
import threading
import os
from typing import cast

class AudioRecorder:
    def __init__(self, output_dir=".tmp", stop_event=None):
        self.output_dir = output_dir
        self.frames = []
        self.is_recording = False
        self.stream = cast(pyaudio.Stream, None)
        self.thread = None
        self.stop_event = stop_event or threading.Event()
        self.audio = pyaudio.PyAudio()
        
        # Audio Config
        self.FORMAT = pyaudio.paInt16
        self.CHANNELS = 1
        self.RATE = 16000
        self.CHUNK = 1024
        
        # Device Selection - Use system default input device
        self.device_index = self._get_default_input_device()

        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def reset(self):
        self.frames = []
        self.is_recording = False
        self.stop_event.clear()
        if self.stream:
            try:
                self.stream.stop_stream()
                self.stream.close()
            finally:
                self.stream = None
        self.thread = None

    def _get_default_input_device(self):
        """Get the system's default input device"""
        try:
            default_device = self.audio.get_default_input_device_info()
            device_index = default_device['index']
            device_name = default_device['name']
            print(f"🎤 Using default microphone: {device_name} (Index {device_index})")
            return device_index
        except Exception as e:
            print(f"⚠️ Could not get default device: {e}")
            print("⚠️ Using None (PyAudio will choose)")
            return None

    def _find_device(self, target_name):
        try:
            count = self.audio.get_device_count()
            for i in range(count):
                info = self.audio.get_device_info_by_index(i)
                name = info.get('name')
                # print(f"Audio Device {i}: {name}") # Debug
                if target_name in name:
                    self.device_index = i
                    print(f"🎤 Found Target Mic: {name} (Index {i})")
                    return
            print("⚠️ Target Mic not found. Using Default.")
        except Exception as e:
            print(f"❌ Device Search Error: {e}")

    def start(self):
        if self.is_recording:
            return

        self.reset()
        self.is_recording = True

        # Open Stream
        try:
            stream = self.audio.open(
                format=self.FORMAT,
                channels=self.CHANNELS,
                rate=self.RATE,
                input=True,
                input_device_index=self.device_index,
                frames_per_buffer=self.CHUNK,
            )
            self.stream = stream
            
            # Start Background Thread for Recording
            self.thread = threading.Thread(target=self._record_loop, args=(stream,), daemon=True)
            self.thread.start()
            print("🎤 Recorder Started")
        except Exception as e:
            print(f"❌ Recorder Error: {e}")
            self.is_recording = False

    def _record_loop(self, stream: pyaudio.Stream):
        while not self.stop_event.is_set():
            try:
                data = stream.read(self.CHUNK, exception_on_overflow=False)  # type: ignore[union-attr]
                self.frames.append(data)
            except Exception as e:
                print(f"❌ Recording Loop Error: {e}")
                break

    def stop(self):
        if not self.is_recording:
            return None

        print("🛑 Recorder Stopping...")
        self.stop_event.set()
        self.is_recording = False

        if self.thread:
            self.thread.join(timeout=1.0)
            self.thread = None

        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
            self.stream = None

        filename = os.path.join(self.output_dir, "recording.wav")
        self._save_wav(filename)
        duration = (len(self.frames) * self.CHUNK) / float(self.RATE)
        file_size = os.path.getsize(filename) if os.path.exists(filename) else 0
        print(f"📊 Frames collected: {len(self.frames)}")
        print(f"📊 Recording duration: {duration:.2f}s")
        print(f"📊 File size: {file_size} bytes")
        return filename

    def _save_wav(self, filename):
        try:
            wf = wave.open(filename, 'wb')
            wf.setnchannels(self.CHANNELS)
            wf.setsampwidth(self.audio.get_sample_size(self.FORMAT))
            wf.setframerate(self.RATE)
            wf.writeframes(b''.join(self.frames))
            wf.close()
            print(f"💾 Audio saved: {filename}")
        except Exception as e:
            print(f"❌ Save Error: {e}")

    def terminate(self):
        self.stop_event.set()
        self.is_recording = False
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=1.0)
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.audio.terminate()
