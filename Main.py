from Listener import Listener
from Speaker import Speaker
from Router import GitHubChat


def main():
    listener = Listener()
    speaker = Speaker()
    ai = GitHubChat()

    speaker.speak("System online. You can speak now.")

    while True:
        print("\nListening...")
        user_text = listener.listen()

        if not user_text:
            continue

        print(f"You: {user_text}")

        if user_text.lower() in ["exit", "quit", "stop"]:
            speaker.speak("Goodbye!")
            break

        reply = ai.ask(user_text)

        if reply:
            print(f"AI: {reply}")
            speaker.speak(reply)
        else:
            speaker.speak("Sorry, I had trouble generating a response.")


if __name__ == "__main__":
    main()
