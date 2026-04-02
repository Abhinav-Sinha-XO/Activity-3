import re, random
from colorama import Fore, init

init(autoreset=True)

places = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

fun_lines = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]

weather_data = {
    "bali": "Sunny 🌞",
    "maldives": "Warm and breezy 🌊",
    "tokyo": "Cloudy ☁️",
    "paris": "Cool and pleasant 🌸",
    "new york": "Chilly ❄️"
}

def clean_text(txt):
    return re.sub(r"\s+", " ", txt.strip().lower())

def suggest_place():
    print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities?")
    choice = clean_text(input(Fore.YELLOW + "You: "))

    if choice in places:
        spot = random.choice(places[choice])
        print(Fore.GREEN + f"TravelBot: You can visit {spot}!")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        ans = clean_text(input(Fore.YELLOW + "You: "))

        if ans == "yes":
            print(Fore.GREEN + f"TravelBot: Great! Enjoy your trip to {spot}!")
        else:
            print(Fore.RED + "TravelBot: Let me suggest another one.")
            suggest_place()
    else:
        print(Fore.RED + "TravelBot: I don't have that category.")
        suggest_place()

def packing():
    print(Fore.CYAN + "TravelBot: Where are you going?")
    place = clean_text(input(Fore.YELLOW + "You: "))

    print(Fore.CYAN + "TravelBot: For how many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {place}:")
    print(Fore.GREEN + "- Carry comfortable clothes")
    print(Fore.GREEN + "- Keep chargers and essentials")
    print(Fore.GREEN + "- Check weather before leaving")

def joke():
    print(Fore.YELLOW + "TravelBot: " + random.choice(fun_lines))

def weather():
    print(Fore.CYAN + "TravelBot: Which place?")
    city = clean_text(input(Fore.YELLOW + "You: "))

    if city in weather_data:
        print(Fore.GREEN + f"TravelBot: Weather in {city.title()} is {weather_data[city]}")
    else:
        print(Fore.RED + "TravelBot: Sorry, I don't have weather info for that place.")

def help_menu():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Recommend places (type 'recommend')")
    print(Fore.GREEN + "- Give packing tips (type 'packing')")
    print(Fore.GREEN + "- Tell a joke (type 'joke')")
    print(Fore.GREEN + "- Show weather (type 'weather')")
    print(Fore.CYAN + "Type 'exit' to quit\n")

def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    user = input(Fore.YELLOW + "Your name: ")
    print(Fore.GREEN + f"Nice to meet you, {user}!")

    help_menu()

    while True:
        msg = clean_text(input(Fore.YELLOW + f"{user}: "))

        if "recommend" in msg:
            suggest_place()
        elif "pack" in msg:
            packing()
        elif "joke" in msg:
            joke()
        elif "weather" in msg:
            weather()
        elif "help" in msg:
            help_menu()
        elif "exit" in msg or "bye" in msg:
            print(Fore.CYAN + "TravelBot: Goodbye! Have a nice day!")
            break
        else:
            print(Fore.RED + "TravelBot: I didn't understand that.")

if __name__ == "__main__":
    chat()