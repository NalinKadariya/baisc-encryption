from cryptography.fernet import Fernet, InvalidToken

fernet = None
print("If you know you know.")
print("new = generate a key | k: KEY = enter a key | e: text | d: text | q = quit")
while True:
    line = input("> ").strip()
    low = line.lower()

    if low in ("q", "quit", "exit"):
        break

    elif low == "new":
        key = Fernet.generate_key().decode()
        fernet = Fernet(key.encode())
        print("Your key (send this to them):")
        print(key)

    elif low.startswith("k:"):
        try:
            fernet = Fernet(line[2:].strip().encode())
            print("Key set.")
        except Exception:
            print("That isn't a valid key.")

    elif low.startswith(("e:", "d:")):
        if fernet is None:
            print("No key yet. Type 'new' or 'k: YOURKEY' first.")
            continue
        text = line[2:].strip()
        if low.startswith("e:"):
            print(fernet.encrypt(text.encode()).decode())
        else:
            try:
                print(fernet.decrypt(text.encode()).decode())
            except InvalidToken:
                print("Couldn't decrypt: wrong key")
    else:
        print("Commands: new, k: KEY, e: text, d: text, q",sep=' ', end="\n")