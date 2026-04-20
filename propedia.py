number = int(input("Insert number for multiplication: "))
for i in range(1,10+1,1):
    wrong = True
    while wrong:
        question = f"{i} x {number} = "
        answer = input(question)
        if answer == "q": exit ()
        elif answer == i*number:
            print("Correct")
            wrong = False
        else:
            print("Try again")

