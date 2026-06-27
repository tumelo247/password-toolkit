"""
==============================================================================
                    PASSWORD TOOLKIT
        A Beginner-Friendly Python Project for GitHub
==============================================================================

WHAT THIS PROGRAM DOES:
    This is a command-line (terminal-based) program with three features:
        1. Generate a strong, random password for you.
        2. Check how strong a password you type in actually is.
        3. Save any password you generate to a text file, so you don't
           forget it.

WHY THIS PROJECT IS GOOD FOR BEGINNERS:
    - It only uses Python's "standard library" (tools that come built
      into Python). You do NOT need to install anything extra with pip.
    - It shows off useful, real-world programming ideas: functions,
      loops, if/else logic, lists, dictionaries, string manipulation,
      regular expressions, and basic file handling (reading/writing files).
    - It is interactive, so it's fun to test and easy to demo to other
      people (great for a GitHub portfolio or a CV/resume project).

HOW TO RUN THIS PROGRAM:
    1. Make sure Python 3 is installed on your computer.
    2. Open a terminal (Command Prompt, PowerShell, or Terminal app).
    3. Move into the folder containing this file using the "cd" command.
    4. Type:  python password_toolkit.py   (or "python3" on Mac/Linux)
    5. Follow the on-screen menu.

Author: YOUR NAME HERE
License: MIT (see LICENSE file)
==============================================================================
"""

# -----------------------------------------------------------------------
# SECTION 1: IMPORTING TOOLS WE NEED
# -----------------------------------------------------------------------
# "import" tells Python: "Go fetch this built-in toolbox so I can use it."
# We don't have to write this code ourselves - smart people already did!

import random  # Gives us tools to make random choices (used to build passwords)
import string  # Gives us ready-made strings like "abcdefg...", "0123456789", etc.
import re      # "re" = Regular Expressions. Lets us search text for patterns
               # (for example: "does this password contain a number?")
import os      # Lets our program talk to the operating system, e.g. check if
               # a file already exists before we write to it.


# -----------------------------------------------------------------------
# SECTION 2: A SMALL LIST OF COMMON / WEAK PASSWORDS
# -----------------------------------------------------------------------
# This is a Python "list" - a collection of items, written between [ ].
# If someone's password matches one of these, we already know it's weak,
# because hackers try these exact words first when guessing passwords.
# (This is a tiny example list - real tools use millions of entries!)

COMMON_WEAK_PASSWORDS = [
    "123456",
    "password",
    "123456789",
    "12345678",
    "qwerty",
    "abc123",
    "111111",
    "letmein",
    "iloveyou",
    "admin",
    "welcome",
    "monkey",
    "dragon",
    "football",
]


# -----------------------------------------------------------------------
# SECTION 3: FUNCTION TO GENERATE A STRONG PASSWORD
# -----------------------------------------------------------------------
# A "function" is a reusable block of code. We define it once with "def",
# and then we can "call" (run) it as many times as we like later on.

def generate_password(length=12, use_symbols=True):
    """
    Generates a random password.

    Parameters (the information this function needs to do its job):
        length (int): how many characters long the password should be.
        use_symbols (bool): True if we want symbols like ! @ # included,
                             False if we only want letters and numbers.

    Returns:
        A randomly generated password as a string of text.
    """

    # string.ascii_lowercase  ->  "abcdefghijklmnopqrstuvwxyz"
    # string.ascii_uppercase  ->  "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    # string.digits           ->  "0123456789"
    # We add these together (using +) to build one big pool of characters
    # that our password can be made from.
    character_pool = string.ascii_lowercase + string.ascii_uppercase + string.digits

    # If the user wants symbols included, we add a set of safe symbols
    # to the character pool as well. (We avoid quotes/backslashes since
    # those can sometimes cause problems when typing passwords elsewhere.)
    if use_symbols:
        character_pool += "!@#$%^&*()-_=+"

    # We must guarantee the password is never shorter than 4 characters,
    # otherwise it would be too weak to be useful. "max()" picks the
    # bigger of the two numbers given to it.
    length = max(4, length)

    # This is a "list comprehension" - a short way of writing a loop that
    # builds a list. In plain English, this line says:
    # "Repeat this 'length' number of times: pick one random character
    #  from character_pool, and add it to a list."
    password_characters = [random.choice(character_pool) for _ in range(length)]

    # random.choice() picks ONE random item from something.
    # The underscore "_" is just a throwaway variable name - we use it
    # when we don't actually need to use the loop counter for anything.

    # "".join(list)  glues all the characters in the list together into
    # a single string of text, with nothing in between them.
    password = "".join(password_characters)

    # "return" sends the finished password back to whoever called this
    # function, so they can use it (print it, save it, etc.)
    return password


# -----------------------------------------------------------------------
# SECTION 4: FUNCTION TO CHECK PASSWORD STRENGTH
# -----------------------------------------------------------------------

def check_password_strength(password):
    """
    Looks at a password and rates how strong it is.

    Parameters:
        password (str): the password we want to check.

    Returns:
        A tuple (score, feedback_list) where:
            score (int): a number from 0 (very weak) to 5 (very strong).
            feedback_list (list of str): tips on how to improve it.
    """

    # We start our score at 0 and add 1 point for every good thing we find.
    score = 0

    # An empty list that we will fill with helpful tips as we go.
    feedback = []

    # --- CHECK 1: Is the password long enough? ---
    # len(password) counts how many characters are in the password.
    if len(password) >= 12:
        score += 1  # += means "add this amount to the current value"
    else:
        feedback.append("Make it at least 12 characters long.")

    # --- CHECK 2: Does it contain a lowercase letter? ---
    # re.search(pattern, text) looks for "pattern" somewhere inside "text".
    # "[a-z]" means "any single character from a to z".
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # --- CHECK 3: Does it contain an uppercase letter? ---
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # --- CHECK 4: Does it contain a digit (number)? ---
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    # --- CHECK 5: Does it contain a symbol? ---
    # Inside [ ], a backslash before a special character tells Python to
    # treat it as a literal character rather than a special instruction.
    if re.search(r"[!@#$%^&*()\-_=+]", password):
        score += 1
    else:
        feedback.append("Add at least one symbol (e.g. ! @ # $ %).")

    # --- CHECK 6: Is it one of the well-known weak passwords? ---
    # .lower() converts the password to lowercase so that "PASSWORD",
    # "password", and "Password" are all treated the same way.
    if password.lower() in COMMON_WEAK_PASSWORDS:
        score = 0  # Automatically fail, no matter what else was true.
        feedback = ["This password is extremely common and unsafe. "
                    "Hackers try passwords like this first. Pick something unique!"]

    # We send back BOTH the score and the list of tips, packaged together
    # inside round brackets ( ). This is called a "tuple".
    return score, feedback


# -----------------------------------------------------------------------
# SECTION 5: FUNCTION TO TURN A SCORE INTO A HUMAN-FRIENDLY LABEL
# -----------------------------------------------------------------------

def score_to_label(score):
    """Converts a numeric score (0-5) into a friendly text label."""

    # A Python "dictionary" stores pairs of "key: value". Here, the key
    # is the score number, and the value is the matching text label.
    labels = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Good",
        4: "Strong",
        5: "Very Strong",
    }

    # .get(score, "Unknown") looks up "score" in the dictionary above.
    # If it isn't found for some reason, it returns "Unknown" instead
    # of crashing the program.
    return labels.get(score, "Unknown")


# -----------------------------------------------------------------------
# SECTION 6: FUNCTION TO SAVE A PASSWORD TO A TEXT FILE
# -----------------------------------------------------------------------

def save_password_to_file(password, filename="generated_passwords.txt"):
    """
    Appends a password to a text file so the user can find it again later.

    Parameters:
        password (str): the password to save.
        filename (str): the name of the file to save it in.
    """

    # "with open(...) as file:" safely opens a file and automatically
    # closes it again when we are done - even if something goes wrong.
    # "a" means "append mode": add new text to the END of the file
    # instead of erasing what was already there.
    with open(filename, "a") as file:
        file.write(password + "\n")  # \n means "start a new line"

    # We let the user know it worked, and tell them exactly where to look.
    full_path = os.path.abspath(filename)  # the full folder location of the file
    print(f"Saved! Your password was added to: {full_path}")


# -----------------------------------------------------------------------
# SECTION 7: THE MENU - SHOWING OPTIONS TO THE USER
# -----------------------------------------------------------------------

def print_menu():
    """Displays the main menu of choices to the user."""

    # Triple-quoted strings let us write multiple lines of text easily.
    print("""
==============================================
            PASSWORD TOOLKIT MENU
==============================================
  1. Generate a strong password
  2. Check the strength of a password
  3. Exit the program
==============================================
""")


# -----------------------------------------------------------------------
# SECTION 8: THE MAIN PROGRAM LOOP
# -----------------------------------------------------------------------
# This function ties everything above together into one interactive
# experience. It keeps asking the user what they want to do until they
# choose to exit.

def main():
    """Runs the main program loop."""

    # A friendly welcome message shown only once, when the program starts.
    print("Welcome to the Password Toolkit!")

    # "while True" creates a loop that repeats FOREVER, until we
    # explicitly tell it to stop with a "break" statement (see below).
    while True:
        print_menu()  # Show the menu every time we loop back around

        # input() pauses the program and waits for the user to type
        # something and press Enter. Whatever they type is given back
        # to us as text (a string), which we store in "choice".
        choice = input("Choose an option (1-3): ").strip()
        # .strip() removes any accidental spaces typed before/after the input

        # --- OPTION 1: Generate a password ---
        if choice == "1":
            # We ask the user how long they want their password to be.
            length_input = input("How many characters should it be? "
                                  "(press Enter for default of 12): ").strip()

            # If the user just pressed Enter without typing anything,
            # length_input will be an empty string "".
            if length_input == "":
                length = 12
            else:
                # We try to convert their answer into a whole number.
                # If they typed something that isn't a number, Python
                # would normally crash here - so we use try/except to
                # catch that problem gracefully instead.
                try:
                    length = int(length_input)
                except ValueError:
                    print("That wasn't a valid number, using default of 12.")
                    length = 12

            # Ask whether they want symbols included too.
            symbols_input = input("Include symbols like ! @ # ? (y/n): ").strip().lower()
            use_symbols = symbols_input != "n"  # default to YES unless they type "n"

            # Call our function from Section 3 to actually build the password.
            new_password = generate_password(length, use_symbols)
            print(f"\nYour new password is:\n   {new_password}\n")

            # Offer to save it so the user doesn't lose it.
            save_choice = input("Save this password to a file? (y/n): ").strip().lower()
            if save_choice == "y":
                save_password_to_file(new_password)

        # --- OPTION 2: Check password strength ---
        elif choice == "2":
            password_to_check = input("Type the password you want to check: ")

            # Call our function from Section 4 to analyse it.
            score, feedback = check_password_strength(password_to_check)
            label = score_to_label(score)

            print(f"\nStrength rating: {label} ({score}/5)")

            # If there is feedback, print every tip on its own line.
            if feedback:
                print("Tips to improve it:")
                for tip in feedback:  # "for" loops through every item in the list
                    print(f"  - {tip}")
            else:
                print("Great job! This is a strong password.")
            print("")  # print an empty line for neat spacing

        # --- OPTION 3: Exit the program ---
        elif choice == "3":
            print("Thanks for using Password Toolkit. Stay safe online!")
            break  # "break" stops the "while True" loop, ending the program

        # --- ANYTHING ELSE: invalid input ---
        else:
            print("That's not a valid choice, please type 1, 2, or 3.\n")


# -----------------------------------------------------------------------
# SECTION 9: PROGRAM ENTRY POINT
# -----------------------------------------------------------------------
# This special "if" statement checks whether this file is being run
# directly (as opposed to being imported into another Python file).
# It's a standard Python convention you'll see in almost every project.

if __name__ == "__main__":
    main()  # Start the program by calling our main() function
