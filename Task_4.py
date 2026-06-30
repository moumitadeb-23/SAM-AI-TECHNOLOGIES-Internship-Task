# ======================================================
# 🤖✨ CHATTY BOT - Interactive Rule-Based Chatbot ✨🤖
# ======================================================

import time

# Function for colorful text
def color(text, code):
    return f"\033[{code}m{text}\033[0m"

# Bot speaking function
def bot_reply(message):
    print(color("\n🤖 Chatty Bot:", "92"), message)
    time.sleep(1)

# Welcome Screen
print(color("=" * 60, "96"))
print(color("🤖✨      WELCOME TO CHATTY BOT      ✨🤖", "95"))
print(color("=" * 60, "96"))

bot_reply("Hello! I am Chatty Bot 😊")
bot_reply("I can chat with you.")
bot_reply("Type 'bye' anytime to exit.\n")

# Chat Loop
while True:

    user = input(color("👤 You: ", "94")).lower()

    if user == "hello" or user == "hi":
        bot_reply("Hi there! 👋 Nice to meet you.")

    elif user == "how are you":
        bot_reply("I'm doing great! 😊 Thanks for asking.")

    elif user == "what is your name":
        bot_reply("My name is Chatty Bot 🤖.")

    elif user == "who made you":
        bot_reply("I was created using Python. 🐍")

    elif user == "time":
        import datetime
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        bot_reply(f"The current time is {current_time} ⏰")

    elif user == "date":
        import datetime
        today = datetime.datetime.now().strftime("%d %B %Y")
        bot_reply(f"Today's date is {today} 📅")

    elif user == "thank you" or user == "thanks":
        bot_reply("You're most welcome! ❤️")

    elif user == "bye":
        bot_reply("Goodbye! 👋 Have a wonderful day.")
        print(color("\n✨ Chat Ended Successfully ✨", "95"))
        break

    else:
        bot_reply("😅 Sorry! I don't understand that. Please try another question.")

print(color("=" * 60, "96"))
print(color("😊 Thank you for using Chatty Bot!", "93"))
print(color("=" * 60, "96"))