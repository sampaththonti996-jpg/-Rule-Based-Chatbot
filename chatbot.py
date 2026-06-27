"""
============================================================
  CodSoft Internship - Task 1: Rule-Based Chatbot
  Author  : [Your Name]
  Version : 1.0
  Description: A simple command-line chatbot that responds
               to common questions using if-else logic.
============================================================
"""

import datetime  # Standard library — for date and time responses


# ----------------------------------------------------------
# RESPONSE FUNCTIONS
# Each function handles one topic and returns a string reply
# ----------------------------------------------------------

def greet():
    """Return a friendly greeting."""
    return "Hello! 👋 Nice to meet you. How can I help you today?"


def how_are_you():
    """Return the chatbot's 'feelings'."""
    return "I'm doing great, thanks for asking! I'm always ready to chat. 😊"


def bot_name():
    """Return the chatbot's name."""
    return "My name is PyBot 🤖 — your friendly Python-powered assistant!"


def what_is_ai():
    """Return a simple explanation of Artificial Intelligence."""
    return (
        "Artificial Intelligence (AI) is the simulation of human intelligence\n"
        "in machines that are programmed to think, learn, and solve problems.\n"
        "Examples include voice assistants, recommendation systems, and chatbots!"
    )


def get_date():
    """Return today's date in a readable format."""
    today = datetime.date.today()
    formatted = today.strftime("%A, %B %d, %Y")  # e.g., Saturday, June 27, 2026
    return f"Today's date is: {formatted} 📅"


def get_time():
    """Return the current local time."""
    now = datetime.datetime.now()
    formatted = now.strftime("%I:%M %p")  # e.g., 10:35 AM
    return f"The current time is: {formatted} ⏰"


def show_help():
    """Display a list of commands the chatbot understands."""
    help_text = """
╔══════════════════════════════════════════════╗
║            PyBot — Available Commands        ║
╠══════════════════════════════════════════════╣
║  hello / hi       →  Get a greeting          ║
║  how are you      →  Ask how I'm doing       ║
║  what is your name→  Learn my name           ║
║  what is ai       →  Learn about AI          ║
║  what is the date →  Get today's date        ║
║  what is the time →  Get the current time    ║
║  help             →  Show this menu          ║
║  bye / exit       →  End the conversation    ║
╚══════════════════════════════════════════════╝
"""
    return help_text


def unknown_input():
    """Return a fallback response for unrecognised input."""
    return "Sorry, I don't understand that. 🤔 Type 'help' to see what I can do!"


# ----------------------------------------------------------
# INPUT NORMALISER
# Cleans user input so comparisons are reliable
# ----------------------------------------------------------

def normalise(text):
    """
    Convert user input to lowercase and strip extra whitespace.
    This makes comparisons case-insensitive and space-tolerant.
    """
    return text.strip().lower()


# ----------------------------------------------------------
# RESPONSE ROUTER
# Maps normalised user input to the correct function
# ----------------------------------------------------------

def get_response(user_input):
    """
    Given a normalised user input string, return the appropriate
    chatbot response by checking known keywords/phrases.
    """

    # --- Greeting checks ---
    if user_input in ("hello", "hi", "hey", "hiya"):
        return greet()

    # --- Well-being check ---
    elif user_input in ("how are you", "how are you?", "how r u"):
        return how_are_you()

    # --- Name check ---
    elif user_input in ("what is your name", "what's your name", "who are you"):
        return bot_name()

    # --- AI definition ---
    elif user_input in ("what is ai", "what is artificial intelligence", "define ai"):
        return what_is_ai()

    # --- Date check (accepts several phrasings) ---
    elif "date" in user_input:
        return get_date()

    # --- Time check ---
    elif "time" in user_input:
        return get_time()

    # --- Help menu ---
    elif user_input == "help":
        return show_help()

    # --- Exit commands — handled in main loop, but caught here too ---
    elif user_input in ("bye", "exit", "quit", "goodbye"):
        return "Goodbye! 👋 Have a wonderful day!"

    # --- Fallback for anything else ---
    else:
        return unknown_input()


# ----------------------------------------------------------
# MAIN CHATBOT LOOP
# Keeps the conversation going until the user says bye
# ----------------------------------------------------------

def main():
    """Entry point — starts the chatbot and runs the main loop."""

    # Welcome banner
    print("=" * 52)
    print("        Welcome to PyBot — AI Intern Project       ")
    print("          CodSoft Internship  |  Task 1            ")
    print("=" * 52)
    print("  Type 'help' to see available commands.")
    print("  Type 'bye' to exit.\n")

    # Main conversation loop
    while True:
        # Get input from the user
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            # Gracefully handle Ctrl+C or piped input ending
            print("\nPyBot: Interrupted. Goodbye! 👋")
            break

        # Skip empty input — just prompt again
        if not user_input.strip():
            print("PyBot: Please type something! (or 'help' for options)\n")
            continue

        # Clean the input
        cleaned = normalise(user_input)

        # Check for exit commands
        if cleaned in ("bye", "exit", "quit", "goodbye"):
            print("PyBot: Goodbye! 👋 It was great chatting with you!\n")
            break  # End the loop and exit the program

        # Get and display the response
        response = get_response(cleaned)
        print(f"PyBot: {response}\n")


# ----------------------------------------------------------
# SCRIPT ENTRY POINT
# ----------------------------------------------------------

if __name__ == "__main__":
    main()