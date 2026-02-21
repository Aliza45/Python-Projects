print("""
Instruction:
1.Tell your friend for giving a secret number that u will not know.
2.if u want to quit the game then press 0(Zero) .
""")


secret_number=int(input("Tell your friend to set a secret number for you: "))
while True:
    guessing_number=int(input("Guessing Number: "))
    if guessing_number==0:
        break
    elif guessing_number==secret_number:
        print("You Won")
        break
    else:   
        print("Try Again")