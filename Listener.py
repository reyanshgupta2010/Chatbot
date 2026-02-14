import speech_recognition as sr
from Config import LANGUAGE, MIC_TIMEOUT, PHRASE_TIME_LIMIT
import sys

class Listener:
    def __init__(self, language=LANGUAGE, mic_timeout=MIC_TIMEOUT, phrase_time_limit=PHRASE_TIME_LIMIT):
        self.language = language
        self.mic_timeout = mic_timeout
        self.phrase_time_limit = phrase_time_limit

        self.recognizer = sr.Recognizer()

        try:
            self.microphone = sr.Microphone()
        except OSError:
            print("[ERROR] No microphone detected. Check your audio device.")
            sys.exit(1)

    def listen(self):
        print("[INFO] Adjusting for ambient noise...")

        with self.microphone as source:
            try:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("[INFO] Listening...")
                
                audio = self.recognizer.listen(
                    source,
                    timeout=self.mic_timeout,
                    phrase_time_limit=self.phrase_time_limit
                )

            except sr.WaitTimeoutError:
                print("[WARNING] No speech detected within time limit.")
                return None

            except Exception as e:
                print(f"[ERROR] Microphone error: {e}")
                return None

        print("[INFO] Recognizing speech...")

        try:
            text = self.recognizer.recognize_google(audio, language=self.language)
            print(f"[SUCCESS] You said: {text}")
            return text

        except sr.UnknownValueError:
            print("[WARNING] Speech was unclear. Could not understand.")
            return None

        except sr.RequestError as e:
            print(f"[ERROR] Speech recognition service failed: {e}")
            return None

        except Exception as e:
            print(f"[ERROR] Unexpected recognition error: {e}")
            return None
