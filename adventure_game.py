def choose(prompt, options):
    print(prompt)
    for key, text in options.items():
        print(f"{key}. {text}")
    while True:
        answer = input("> ").strip().lower()
        if answer in options:
            return answer
        print("Choose a valid option.")


print("Welcome to the Haunted Forest!")

choice = choose("A fork appears in the path.", {"1": "Take the left trail", "2": "Take the right trail"})
if choice == "1":
    print("You find a friendly wizard who gives you a magic key.")
else:
    print("A troll blocks the bridge and demands 5 coins.")

choice = choose("What will you do?", {"1": "Enter the hidden cave", "2": "Return home"})
if choice == "1":
    print("You discover a dragon—but it turns out to be lonely.")
else:
    print("You return home safely, but wonder what you missed.")

print("The End.")
