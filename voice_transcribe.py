#!/usr/bin/env python3
"""
Voice Transcription Tool
Hold a hotkey, speak, and have your voice transcribed at the cursor position.
"""

import os
import sys
import numpy as np
import sounddevice as sd
import soundfile as sf
import whisper
import tempfile
import pyperclip
from pynput import keyboard
from pynput.keyboard import Key, Controller
import threading
import queue

# Configuration
HOTKEY = {keyboard.Key.cmd_r}  # Right Command key - change this to your preferred hotkey
SAMPLE_RATE = 16000  # Whisper works best with 16kHz audio
CHANNELS = 1  # Mono audio

class VoiceTranscriber:
    def __init__(self):
        print("Loading Whisper model... (this may take a minute on first run)")
        self.model = whisper.load_model("base")  # Options: tiny, base, small, medium, large
        print("Whisper model loaded successfully!")

        self.recording = False
        self.audio_queue = queue.Queue()
        self.current_keys = set()
        self.keyboard_controller = Controller()

    def start_recording(self):
        """Start recording audio"""
        if not self.recording:
            self.recording = True
            self.audio_data = []
            print("\n🎤 Recording... (hold the key)")

            # Start recording in a separate thread
            self.record_thread = threading.Thread(target=self._record_audio)
            self.record_thread.start()

    def _record_audio(self):
        """Record audio in a separate thread"""
        try:
            with sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS, dtype='float32') as stream:
                while self.recording:
                    data, _ = stream.read(1024)
                    self.audio_data.append(data.copy())
        except Exception as e:
            print(f"❌ Error recording audio: {e}")
            self.recording = False

    def stop_recording(self):
        """Stop recording and transcribe"""
        if self.recording:
            self.recording = False
            print("⏹️  Recording stopped, transcribing...")

            if self.record_thread:
                self.record_thread.join()

            if not self.audio_data:
                print("⚠️  No audio recorded")
                return

            # Process the recorded audio
            threading.Thread(target=self._transcribe_and_paste).start()

    def _transcribe_and_paste(self):
        """Transcribe the audio and paste the text"""
        try:
            # Combine all audio chunks
            audio_array = np.concatenate(self.audio_data, axis=0)

            # Save to temporary file
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_file:
                tmp_filename = tmp_file.name
                sf.write(tmp_filename, audio_array, SAMPLE_RATE)

            # Transcribe using Whisper
            result = self.model.transcribe(tmp_filename, fp16=False)
            text = result['text'].strip()

            # Clean up temp file
            os.unlink(tmp_filename)

            if text:
                print(f"📝 Transcribed: {text}")

                # Copy to clipboard and paste
                pyperclip.copy(text)

                # Simulate Cmd+V to paste
                with self.keyboard_controller.pressed(Key.cmd):
                    self.keyboard_controller.press('v')
                    self.keyboard_controller.release('v')

                print("✅ Text pasted!")
            else:
                print("⚠️  No speech detected")

        except Exception as e:
            print(f"❌ Error during transcription: {e}")

    def on_press(self, key):
        """Handle key press events"""
        self.current_keys.add(key)

        # Check if hotkey combination is pressed
        if HOTKEY.issubset(self.current_keys):
            self.start_recording()

    def on_release(self, key):
        """Handle key release events"""
        if key in self.current_keys:
            self.current_keys.remove(key)

        # If hotkey is released, stop recording
        if key in HOTKEY and self.recording:
            self.stop_recording()

    def run(self):
        """Start the hotkey listener"""
        print(f"\n✨ Voice Transcriber is running!")
        print(f"📌 Hold RIGHT COMMAND key to record")
        print(f"🛑 Press Ctrl+C to exit\n")

        # Start keyboard listener
        with keyboard.Listener(on_press=self.on_press, on_release=self.on_release) as listener:
            listener.join()

def main():
    try:
        transcriber = VoiceTranscriber()
        transcriber.run()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
