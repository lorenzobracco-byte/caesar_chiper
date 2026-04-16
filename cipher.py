def main() -> str:
    var_scelta = input("Vuoi cifrare o decifrare? (c/d) ")

    if var_scelta == "c":
        stringa = input("Inserisci la stringa da cifrare: ")
        chiave = int(input("Inserisci la chiave di cifratura (numero intero): "))

        return encrypt(stringa, chiave)
    elif var_scelta == "d":
        stringa = input("Inserisci la stringa da decifrare: ")
        chiave = int(input("Inserisci la chiave di decifratura (numero intero): "))

        return encrypt(stringa, -chiave)


def encrypt(text: str, key: int) -> str:
    result = ""

    for i in range(len(text)):
        char = text[i]

        if char.isupper():
            result += chr((ord(char) + key - 65) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) + key - 97) % 26 + 97)
        else:
            result += char

    print(result)
    return result


main()





