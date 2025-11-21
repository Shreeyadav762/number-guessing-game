import random
x=random.randint(1,100)
attempts=0
while(True):
  num=int(input("enter any number between 1 to 100:"))
  attempts=attempts+1
  if x>num:
    print("target no. is so high")
  elif x<num:
    print("target no. is so low")
  elif x==num:
    print("Congratulations!!!,you guessed the correct number in ",attempts,"th attempt")
    break
