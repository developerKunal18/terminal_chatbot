import random
import datetime
import time
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

responses = {
    "hello": ["Hey there!", "Hello! 👋", "Hi! How are you today?"],
    "how are you": ["I'm just a bunch of Python code, but I'm feeling great!", "Doing awesome! You?"],
    "name": ["I'm PyBot, your friendly terminal assistant 🤖", "You can call me Matrix Jr."],
    "time": [f"The time is {datetime.datetime.now().strftime('%I:%M %p')}"],
    "date": [f"Today’s date is {datetime.datetime.now().strftime('%B %d, %Y')}"],
    "joke": [
        "Why did the function return early? Because it had a base case 😂",
        "I told my computer I needed a break... it said 'You seem stressed, want me to crash?' 💥",
        "What’s a Python’s favorite snack? Bytes! 🐍"
    ],
    "bye": ["Goodbye!", "See you later 👋", "Bye! Have a productive day!"],
    "love": ["Aww ❤️ I appreciate that!", "I’m just code, but I feel the love! 💚"],
    "default": ["Interesting...", "Hmm, tell me more!", "I’m not sure about that, but it sounds cool!"]
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return random.choice(responses["default"])

def main():
    clear()
    print("🤖 PyBot Terminal Assistant\n")
    print("Type 'bye' to exit.\n")
    time.sleep(0.5)

    while True:
        user_input = input("🧑 You: ")
        if user_input.lower() in ["bye", "exit", "quit"]:
            print("🤖 PyBot: " + random.choice(responses["bye"]))
            break
        response = get_response(user_input)
        time.sleep(0.5)
        print("🤖 PyBot:", response)

if __name__ == "__main__":
    main()
