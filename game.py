import random

def Game():
    print("\nWelcome The Number Guessing Game !\n")
    user_ans = int(input("Guess The Number in 1 to 100 : "))
    
    while True:
        numbers = []
        for i in range(1,101):
            numbers.append(i)
        computer_ans = random.choice(numbers)

        if user_ans == computer_ans:
            print("You Win!")
            user_ans = input("Paly Again YES OR NO : ").lower()
            if user_ans == "yes":
                i=0
                continue
            else:
                break
        else:
            print("Computer Win!")
            user_ans = input("Try Guess The Number Aginy : ")
            
Game()




        








