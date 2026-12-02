import random
from jokes import programming_jokes, animal_jokes, dad_jokes

"""
Main function for Joking Around
"""

def main():

    # Print welcome message
    print("(☛´∀｀*)☛ WELCOME TO JOKING AROUND")
    print("🤣You might find a thing or two funny in here🤣")
    print()

    # Menu loop
    running = True
    while running:

    # Menu 
        print("1. Programming Jokes")
        print("2. Animal Jokes")
        print("3. Dad Jokes")
        print("4. Random Jokes")
        print("5. Exit")
        print()

        # User input for menu choices & displaying jokes at random
        choice = input("Please select one of the menu options: ")
        if choice == "1" or choice == "Programming Jokes":
            joke = random.choice(programming_jokes)
            print()
            print(joke)
            print()
        elif choice == "2" or choice == "Animal Jokes":
            joke = random.choice(animal_jokes)
            print()
            print(joke)
            print()
        elif choice == "3" or choice == "Dad Jokes":
            joke = random.choice(dad_jokes)
            print()
            print(joke)
            print()

        # Assigning random variable for all jokes
        elif choice == "4" or choice == "Random Jokes":
            random_jokes = programming_jokes + animal_jokes + dad_jokes
            joke = random.choice(random_jokes)
            print()
            print(joke)
            
        elif choice == "5" or choice == "Exit":
            print("┐( ͡° ʖ̯ ͡°)┌ OKAY BYE!")
            running = False

        # Handling invalid inputs
        else: 
            print("(╯°□°）╯ HEY WRONG CHOICE BUDDY. CHOOSE BETWEEN 1 AND 5!")

main()