import random
print("======Dice🎲 Roller======")
while True:
 option = random.randint(1,6)
 roll=input("Enter roll to roll the dice or enter exit:")
 if roll=='roll':
    print("it's a :",option)
 elif roll== 'exit':
    print("Goodbye, Press F5 to roll the dice again")
    break
 else:
    print("invalid word entered")