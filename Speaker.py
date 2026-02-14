import pyttsx3
import sys
import threading

from Config import (
    TTS_RATE,
    TTS_VOLUME,
    TTS_VOICE_INDEX,
    DEBUG
)


class Speaker:
    def __init__(self):
        try:
            # Force Windows SAPI5 driver
            self.engine = pyttsx3.init(driverName="sapi5", debug=False)
        except Exception as e:
            print(f"[FATAL] TTS engine initialization failed: {e}")
            print("[HINT] Make sure pywin32 is installed and pywin32_postinstall was run.")
            sys.exit(1)

        self._configure_engine()
        self._lock = threading.Lock()

        if DEBUG:
            print("[INFO] Speaker initialized successfully.")

    def _configure_engine(self):
        # Speech rate
        try:
            self.engine.setProperty("rate", TTS_RATE)
        except Exception as e:
            print(f"[WARNING] Failed to set TTS rate: {e}")

        # Volume
        try:
            self.engine.setProperty("volume", TTS_VOLUME)
        except Exception as e:
            print(f"[WARNING] Failed to set TTS volume: {e}")

        # Voice
        try:
            voices = self.engine.getProperty("voices")
            if not voices:
                print("[WARNING] No voices found.")
                return

            if TTS_VOICE_INDEX >= len(voices):
                print("[WARNING] Invalid voice index. Using default voice.")
                return

            self.engine.setProperty("voice", voices[TTS_VOICE_INDEX].id)

        except Exception as e:
            print(f"[WARNING] Failed to set voice: {e}")

    def speak(self, text: str):
        if not text or not isinstance(text, str):
            if DEBUG:
                print("[WARNING] Empty or invalid text passed to Speaker.")
            return

        with self._lock:  # Prevent overlapping speech
            if DEBUG:
                print(f"[INFO] Speaking → {text}")

            try:
                self.engine.say(text)
                self.engine.runAndWait()

                if DEBUG:
                    print("[SUCCESS] Speech completed.")

            except RuntimeError as e:
                print(f"[ERROR] TTS runtime error: {e}")

            except Exception as e:
                print(f"[ERROR] Unexpected TTS error: {e}")

    def stop(self):
        try:
            self.engine.stop()
            if DEBUG:
                print("[INFO] Speech stopped.")
        except Exception as e:
            print(f"[ERROR] Failed to stop speech: {e}")
