import random
import string 

def display_menu():
    #Here we display the main menu options
    print("\n" + "=" * 50)
    print("Password Generator v1")
    print("1. Generate Password")
    print("2. Quit")
    print("=" *50)

def user_choice():
    #Taking user's imput
    while True:
        try:
            choice = int(input("Please choose an option (1 - 2): "))
            if choice in [1,2]:
                return choice
            else :
                print("Invalid choice!! Please select one of the available options!")
        except ValueError:
            print("Invalid Input! please enter a number!!")

def user_preferences():
    #User preferences for pw generation
    print("\n PASSWORD GENERATION")
    print("-" * 30)

    #Getting password lenght
    while True:
        try:
            length = int(input("Indicate the lenght of your password (8 - 20): "))
            if 8 <= length <= 20:
                break
            else:
                print("The lenght of your password must be between 8 and 20!!!!")
        except ValueError:
            print("Please enter a valid number.")

    print("\n Select the character types to you would like to include: ")

    include_lower = input("Include lowercase letters? (y/n) : ").lower() == 'y'
    include_upper = input("Include uppercase letters? (y/n) : ").lower()== 'y'
    include_numbers = input("Include numbers? (y/n) : ").lower()== 'y'
    include_symbols = input("Include symbols? (y/n) : ").lower()== 'y'

    #Ensuring at least one character type is selected by the user

    if not any([include_lower , include_upper , include_numbers , include_symbols]):
        print("No character types selected! Now using lowercase by default.")
        include_lower = True

    return length, include_lower , include_upper , include_numbers , include_symbols

def password_generation(length, include_lower , include_upper , include_numbers , include_symbols):

    #Time to generate a password based on user's preferences

    #Character pool based on preferences 
    characters = ""

    if include_lower:
        characters += string.ascii_lowercase
    if include_upper:
        characters += string.ascii_uppercase
    if include_numbers:
        characters += string.digits
    if include_symbols:
        characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    #Now we generate the password 

    password = ""
    for i in range(length):
        password += random.choice(characters)

    return password

def display_password_info(password, length, include_lower, include_upper, include_numbers, include_symbols):
    #Display the generated password with formatting 
    print("\n" + "=" *50)
    print("Your password has been generated successfully!")
    print("-" *50)
    print(f"Your Password: {password}")
    print(f"Lenght: {length} characters")

    print("\nCharacter Types Used:")
    if include_lower:
        print("- Lowercase letters")
    if include_upper:
        print("- Uppercase letters")
    if include_numbers:
        print("- Numbers")
    if include_symbols:
        print("- Symbols")
    print("-" * 50)


def main():
    #Main program loop
    print("Welcome to password Generator v1!")

    while True:
        display_menu()
        choice = user_choice()

        if choice == 1:
            #generate password workflow
            length, include_lower, include_upper, include_numbers, include_symbols = user_preferences()

            password = password_generation(length, include_lower, include_upper, include_numbers, include_symbols)
            display_password_info(password, length, include_lower, include_upper, include_numbers, include_symbols)

            generate_again = input("\nGenerate another password? (y/n): ")

            if generate_again != 'y':
                print("Thanks for using Password Generator v1!")
                break
        elif choice == 2 :
            print("Thanks for using Password Generator v1!")
            break

if __name__ == "__main__":
    main()



