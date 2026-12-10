Module 2 — Lesson 4: Functions
Student: Marian Sofie M. Suba
Date: 12/10/26

============================================
WHAT IS THIS TOPIC? (explain it like you're
teaching a friend who's never coded before)
============================================

A function works like a recycling machine that turns an item into something new.
Let's say a plastic bottle represents a value, while a container represents a variable'
because it stores that value. Now, once you put the plastic bottle inside a recycling machine.
The machine represents our function. It then takes the bottle, processes it, and turns it into
a new reusable item.

============================================
KEY VOCABULARY
============================================
match - checks a value from a variable then compares it to find an existing match.
def - is how you define a function.
variable() - calls the function

============================================
MY OWN EXAMPLE(S)
============================================
Write at least one working example below that you
came up with yourself — not copied from class.
"""
def call_bella():
    print("\nCalling Bella...\nHello! I'm Bella!")

def call_john():
    print("\nCalling John...\nGreetings! This is John speaking.")

def call_maverick():
    print("\nCalling Maverick...\nSup! Name's Maverick. What do you want?")


call_someone = input("Who do you want to call?\n1. Bella\n2. John\n3. Maverick\n")

match call_someone:

    case "Bella":
         call_bella()

    case "John":
        call_john()

    case "Maverick":
        call_maverick()

    case _:
        print("You called no one.")

"""
============================================
A MISTAKE I MADE (or one I want to avoid)
============================================

The function will not work if you put it in the wrong order.
Like, putting the call function before the actual function itself.
It would leave an error because it couldn't find the function to call.

============================================
HOW THIS CONNECTS TO SOMETHING ELSE
============================================
[optional]
"""
