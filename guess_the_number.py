import random
def get_hint(secret_number, guess): 

    difference = abs(secret_number - guess)

    if guess < secret_number:
        if difference <= 3:
            return"\n 🔥 So close , but a little bit small!"
        elif difference <= 10:
             return"\n 🥸 So close , but so far , too small!"
        else:
             return"\n ❄️ Too far , so small!"

    elif guess > secret_number:
        if difference <= 3:
            return"\n 🥵 So close , but a little bit too big!" 
        elif difference <= 10:
             return"\n 🤯 So close , but so far , too big!"
        else:
             return"\n 😡 To far , so big!"
def choose_difficulty():
    
    max_try_easy = 10
    max_try_medium = 5
    max_try_hard = 3
   
    while True:
        diff = input("Difficulty levels: EASY , MEDIUM , HARD!\n").upper()
        if diff == "EASY":
            return max_try_easy
        elif diff == "MEDIUM":
            return max_try_medium
        elif diff == "HARD":
            return max_try_hard
        else:
            print("Please choose the difficulty...")

    
def play_game():

    secret_number = random.randint(1,100)
    tryy = 0
    max_try= choose_difficulty()

    print("""
================================
       GUESS THE NUMBER
================================
The number is between 1 & 100

Succes!
================================
""")
    print(f"Be careful , you got only {max_try} lives!")
    while tryy < max_try:
        tryy += 1
        try_remaining = max_try - tryy
        while True:
            try:
                guess = int(input("Guess the number: "))
                break
            except ValueError:
                print("Please enter a number...")
   
        if secret_number == guess:

            print("Congrats, you won!🎉")
            return True

        print(get_hint(secret_number,guess))
    
        print("You have", try_remaining, "tries\n")
        print("Lifes: ", "❤️" * try_remaining)


    if tryy == max_try and guess != secret_number:
        print("\nYou lose!😵")
        print("\nThe secret number was: ", secret_number)
        return False


def play_again():
    response = input("Do you want to play again?🤗  ").lower()
    if response == "yes":
        return True
    else: 
        return False
score = 0
while True:
    result = play_game()
    if result == True:
        score += 1
    print("The score is: ", score)
    if not play_again():
        break
