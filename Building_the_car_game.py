command=""
started=False
while True:
    command=input(">").lower()
    if command=="start":
        if started:
            print("The car is already started...")
        else:
            started=True
            print("Car Started... Ready to go!")
    elif command=="stop":
        if not started:
            print("The car is already stopped...")
        else:
            started=False
            print("Car Stopped...")
    elif command=="help":
        print("""
Start - Start the Car
Stop - Stop the Car
Quit - Quit
        """)
    elif command=="quit":
        break
    else:
        print("I don't understand that...")