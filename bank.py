get_input = input("Greeting: ").capitalize()

if get_input.startswith("Hello"):
    print("$0")
elif get_input.startswith("H") and not get_input.startswith("Hello"):
    print("$20")
else:
    print("$100")