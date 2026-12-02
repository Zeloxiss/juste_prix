from random import randint
from constants import MIN, MAX

def check_prompt(prompt: str):
    return prompt.strip().isnumeric()

def play(a = MIN, b = MAX):
    target = randint(a, b)
    has_won = False
    print(f"Vous cherchez un nombre entre {a} et {b}. Bonne chance !")
    while has_won == False:
        prompt = input("Entrez votre proposition: ")
        if check_prompt(prompt):
            answer = int(prompt)
        else:
            print("Proposition invalide: Entrez un nombre")
            continue
        answer = int(prompt)
        
        if answer < 0:
            print("Proposition invalide: Votre nombre ne peut pas être négatif")
            continue
        else:
            if target > answer:
                print("C'est plus !")
            elif target < answer:
                print("C'est moins !")
            elif target == answer:
                has_won = True
                print("C'est ça!")
    print("Félicitations, vous avez gagné !")
    main_menu()

def main_menu():
    ask = input("Nouvelle partie ? (Y / N) ")
    if ask == "Y" or ask == "Yes":
        play()
    elif ask == "N" or ask == "No":
        exit()
    else:
        print("Réponse invalide")
        main_menu()

play()