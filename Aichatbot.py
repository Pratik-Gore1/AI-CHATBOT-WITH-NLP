# General Purpose NLP Chatbot
# Task 3 - AI Chatbot using Python and NLTK

import nltk
import random
import string
import datetime

nltk.download('punkt')

responses = {
    "hello": ["Hello! How can I help you today?", "Hi there!"],
    "hi": ["Hi!", "Hello!"],
    "how are you": ["I'm doing great!", "All good here!"],
    "name": ["I am a simple AI chatbot created in Python."],
    "weather": [
        "I cannot check live weather, but you can use a weather app.",
        "Please check your local weather service for updates."
    ],
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the computer get cold? It forgot to close Windows."
    ],
    "study": [
        "Study regularly in small sessions for better learning.",
        "Practice daily to improve your skills."
    ],
    "food": [
        "Make sure to eat healthy and stay hydrated!",
        "A balanced diet keeps your mind active."
    ],
    "help": [
        "You can ask me about time, date, jokes, study tips, or general chat."
    ],
    "bye": ["Goodbye!", "See you later!"],
    "default": [
        "Sorry, I didn't understand that.",
        "Can you ask something else?"
    ]
}

def clean_text(text):
    text = text.lower()
    return text.translate(str.maketrans('', '', string.punctuation))

def get_time():
    return "Current time is " + datetime.datetime.now().strftime("%H:%M:%S")

def get_date():
    return "Today's date is " + datetime.datetime.now().strftime("%d %B %Y")

def chatbot_response(user_input):
    text = clean_text(user_input)

    if "time" in text:
        return get_time()

    if "date" in text:
        return get_date()

    for key in responses:
        if key in text:
            return random.choice(responses[key])

    return random.choice(responses["default"])

print("Chatbot running. Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")

    if clean_text(user_input) == "bye":
        print("Bot:", random.choice(responses["bye"]))
        break

    print("Bot:", chatbot_response(user_input))
