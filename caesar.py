# Laboratory Work no. 1 - Caesar Cipher
# Task 1.1 - Caesar cipher over the Romanian alphabet
# Task 1.2 - Caesar cipher with two keys (shift + keyword) over the Romanian alphabet

# Romanian alphabet, n = 31 (Table 2). The code of a letter is its index in this list.
ALPHABET = ["A", "Ă", "Â", "B", "C", "D", "E", "F", "G", "H", "I", "Î", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "Ș", "T", "Ț", "U", "V", "W", "X", "Y", "Z"]
N = len(ALPHABET)


def normalize_letter(ch):
    # S and T with cedilla are treated as the same letters as S and T with comma below
    if ch == "Ş" or ch == "ş":
        return "Ș"
    if ch == "Ţ" or ch == "ţ":
        return "Ț"
    return ch.upper()


def get_code(letter, alphabet):
    # returns the position of the letter in the alphabet (A = 0, Ă = 1, ...)
    for i in range(len(alphabet)):
        if alphabet[i] == letter:
            return i
    return -1


def prepare_text(text):
    # converts to uppercase and removes spaces
    result = ""
    for ch in text:
        if ch != " ":
            result = result + normalize_letter(ch)
    return result


def find_invalid_char(text):
    # returns the first character that is not a Romanian letter or a space, or None
    for ch in text:
        if ch == " ":
            continue
        if get_code(normalize_letter(ch), ALPHABET) == -1:
            return ch
    return None


def read_key():
    while True:
        value = input("Enter the key (integer from 1 to 30): ").strip()
        if value.isdigit() and 1 <= int(value) <= 30:
            return int(value)
        print("Invalid key! The key must be an integer between 1 and 30 inclusive.")


def read_text(message):
    while True:
        text = input(message)
        bad = find_invalid_char(text)
        if bad is not None:
            print("Invalid character: '" + bad + "'")
            print("Allowed characters: letters of the Romanian alphabet A-Z, a-z, Ă Â Î Ș Ț, ă â î ș ț and spaces.")
        elif prepare_text(text) == "":
            print("The text is empty! Please enter at least one letter.")
        else:
            return prepare_text(text)


def read_keyword():
    while True:
        word = input("Enter the keyword (only Romanian letters, at least 7 letters): ").strip()
        bad = None
        for ch in word:
            if get_code(normalize_letter(ch), ALPHABET) == -1:
                bad = ch
                break
        if bad is not None:
            print("Invalid character in keyword: '" + bad + "'")
            print("The keyword may contain only letters of the Romanian alphabet (A-Z, a-z, Ă Â Î Ș Ț, ă â î ș ț), without spaces.")
        elif len(word) < 7:
            print("The keyword is too short (" + str(len(word)) + " letters). It must have at least 7 letters.")
        else:
            return prepare_text(word)


def build_permuted_alphabet(keyword):
    # first the letters of the keyword (each only once), then the rest of the alphabet in order
    new_alphabet = []
    for letter in keyword:
        if letter not in new_alphabet:
            new_alphabet.append(letter)
    for letter in ALPHABET:
        if letter not in new_alphabet:
            new_alphabet.append(letter)
    return new_alphabet


def encrypt(text, key, alphabet):
    # c = (x + k) mod n
    result = ""
    for letter in text:
        x = get_code(letter, alphabet)
        result = result + alphabet[(x + key) % N]
    return result


def decrypt(text, key, alphabet):
    # m = (y - k) mod n, if the result is negative we add n
    result = ""
    for letter in text:
        y = get_code(letter, alphabet)
        x = y - key
        if x < 0:
            x = x + N
        result = result + alphabet[x]
    return result


def print_alphabet(alphabet):
    line1 = ""
    line2 = ""
    for i in range(len(alphabet)):
        line1 = line1 + str(i).rjust(3)
        line2 = line2 + alphabet[i].rjust(3)
    print(line1)
    print(line2)


def choose_operation():
    while True:
        op = input("Choose operation: 1 - encryption, 2 - decryption: ").strip()
        if op == "1" or op == "2":
            return op
        print("Invalid option! Please enter 1 or 2.")


def task1():
    print("\n--- Task 1.1: Caesar cipher (Romanian alphabet, n = 31) ---")
    op = choose_operation()
    key = read_key()
    if op == "1":
        text = read_text("Enter the message: ")
        print("Prepared message:", text)
        print("Ciphertext:", encrypt(text, key, ALPHABET))
    else:
        text = read_text("Enter the ciphertext: ")
        print("Decrypted message:", decrypt(text, key, ALPHABET))


def task2():
    print("\n--- Task 1.2: Caesar cipher with two keys (Romanian alphabet, n = 31) ---")
    op = choose_operation()
    key1 = read_key()
    key2 = read_keyword()
    new_alphabet = build_permuted_alphabet(key2)
    print("Keyword:", key2)
    print("Permuted alphabet:")
    print_alphabet(new_alphabet)
    if op == "1":
        text = read_text("Enter the message: ")
        print("Prepared message:", text)
        print("Ciphertext:", encrypt(text, key1, new_alphabet))
    else:
        text = read_text("Enter the ciphertext: ")
        print("Decrypted message:", decrypt(text, key1, new_alphabet))


def main():
    print("Romanian alphabet (n = 31):")
    print_alphabet(ALPHABET)
    while True:
        print("\nMenu:")
        print("1 - Caesar cipher (Task 1.1)")
        print("2 - Caesar cipher with permutation / two keys (Task 1.2)")
        print("0 - Exit")
        choice = input("Your choice: ").strip()
        if choice == "1":
            task1()
        elif choice == "2":
            task2()
        elif choice == "0":
            break
        else:
            print("Invalid option! Please enter 0, 1 or 2.")


if __name__ == "__main__":
    main()
