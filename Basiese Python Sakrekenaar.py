# Command Prompt Sakrekenaar

import os  #Word gebruik om die 'clear' te laat werk


# ---------------------------------------------------------------
# Rekenkundige funksies: elke bewerking is in sy eie funksie
# ---------------------------------------------------------------

def add(number_1, number_2):
    # Tel twee getalle saam
    return number_1 + number_2


def subtract(number_1, number_2):
    # Trek die eerste getal van die tweede een af
    return number_1 - number_2


def multiply(number_1, number_2):
    # Maal die twee getalle saam
    return number_1 * number_2


def divide(number_1, number_2):
    # Deel die eerste getal met die tweede een
    # Mag nie deur 0 gedeel word nie
    if number_2 == 0:
        return "Error: Kan nie deur 0 deel nie"
    return number_1 / number_2


# ---------------------------------------------------------------
# Helper funksies
# ---------------------------------------------------------------

def clear_output():
    # Word gebruik om die skerm skoon te maak
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def show_menu():
    # Wysig die opsies wat die gebruiker kan kies
    print("=============================")
    print("      Basiese Sakrekenaar")
    print("=============================")
    print("  +  Plus")
    print("  -  Minus")
    print("  *  Maal")
    print("  /  Deel")
    print("  c  Maak skerm skoon")
    print("  q  Eindig")
    print("=============================")


def get_number(prompt):
    # Vra die gebruiker vir 'n getal en hou aan vra totdat 'n geldige getal ingevoer word.
    # Hierdie keer die program om nie te crash nie
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("Dis nie 'n geldige nommer nie. Probeer asseblief weer.")


# Hoof Program

# Wagveranderlike: die lus bly loop solank as wat dit Waar (True) is.
# Wanneer die gebruiker kies om af te sluit, word dit op False gestel en eindig die lus.
running = True

show_menu()

while running:
    # Vra die gebruiker watse funksie hulle wil gebruik
    choice = input("\nKies 'n funksie (+, -, *, /, c, q): ").strip().lower()

    if choice == "q":
        running = False
        print("Totsiens!")

    elif choice == "c":
        # Maak die skerm skoon
        clear_output()
        show_menu()

    elif choice in ("+", "-", "*", "/"):
        # Kry die eerste twee nommers van die gebruiker
        first_number = get_number("Tik jou eerste nommer: ")
        second_number = get_number("Tik jou tweede nommer: ")

        # Roep die funksie wat die gebruiker gekies het
        if choice == "+":
            answer = add(first_number, second_number)
        elif choice == "-":
            answer = subtract(first_number, second_number)
        elif choice == "*":
            answer = multiply(first_number, second_number)
        else:
            answer = divide(first_number, second_number)

        # Vertoon die antwoord
        print("Resultaat: " + str(answer))

    else:
        # As die gebruiker iets in tik wat nie 'n opsie is nie
        print("Ongeldige invoer. Kies asseblief +, -, *, /, c of q.")