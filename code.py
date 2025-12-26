import re, random 
from colorama import Fore, init 
init(autoreset = True)

destinations = {

"beaches": ["Bali", "Maldives", "Phuket"],

"mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],

"cities": ["Tokyo", "Paris", "New York"]

}

jokes = [

"Why don't programmers like nature? Too many bugs!",

"Why did the computer go to the doctor? Because it had a virus!",

"Why do travelers always feel warm? Because of all their hot spots!"

]

def cleaninput(text):
    return re.sub(r"\s+", " ", text.strip().lower())
def recommend():
    print(Fore.CYAN + "TravelBot : Beaches, Mountains, or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = cleaninput(preference)

    if preference in destinations: 
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"travelbot : how about {suggestion}?")
        print(Fore.CYAN + "travelbot : do u like it? (yes/no)")
        answer = input(Fore.YELLOW + "You : ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"travelbot : Awesome!! Enjoy {suggestion}!!")
        elif answer == "no":
            print(Fore.RED + "travelbot : lets try another")
            recommend()
        else:
            print(Fore.RED + "Travelbot : i'll suggest again")
            recommend()
    else: 
        print(Fore.RED + "travelbot: sorry, i dont have that type of destination :()")
    showhelp()

def tips():
    print(Fore.CYAN + "travelbot: Where to?")
    location = cleaninput(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "Travelbot: how many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + F"Travelbot: packing tips for {days} days in {location}: ")
    print(Fore.GREEN + "- Pack versatile clothes")
    print(Fore.GREEN + "-bring snacks and drinks")
    print(Fore.GREEN + "- check the weather forecast")

def tell_joke():
    print(Fore.MAGENTA + f"travelbot : {random.choice(jokes)}")
def showhelp():
    print(Fore.MAGENTA + "\nI can: ")
    print(Fore.GREEN + "-suggest travel spots (say 'recommendation')")
    print(Fore.GREEN + "-offer packing tips (say 'packing')")
    print(Fore.GREEN + "-tell a joke (say 'joke')")
    print(Fore.CYAN + "type 'exit' or 'bye' to end\n")

def chat():
    print(Fore.CYAN + "Hello im travelbot!!")
    name = input(Fore.YELLOW + "your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}!")
    showhelp()

    while True: 
        userinput = input(Fore.YELLOW + f"{name} : ")
        userinput = cleaninput(userinput)

        if "recommend" in userinput or "suggest" in userinput:
            recommend()
        elif "pack" in userinput or "packing" in userinput:
            tips()
        elif "joke" in userinput or "funny" in userinput:
            tell_joke()
        elif "help" in userinput:
            showhelp()
        elif "exit" in userinput or "bye" in userinput:
            print(Fore.CYAN + "Travelbot: SAFE TRAVELSS! GOODBYEE!")
        else:
            print(Fore.RED + "Travelbot: Could you rephrase?")

if __name__ == "__main__":
    chat()