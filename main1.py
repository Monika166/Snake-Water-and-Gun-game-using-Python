'''
1 for snake 
-1 for water 
0 for gun
'''
#generating random numbers
import random
computer=random.choice([-1,0,1])
yourstr=input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
#Checking if entered choice is valid or not
if yourstr not in youDict:
    print("Something went wrong! Please enter s, w, or g.")
else:
    you=youDict[yourstr]#converting the entered choice into number
    revDict={1:"Snake",-1:"Water",0:"Gun"}#Helps to print the entered choice
    print(f"You Chose: {revDict[you]}\nComputer Chose: {revDict[computer]}")
    if(computer==you):
     print("Its's a draw")
    else:
     if(computer==-1 and you==1):
        print("you win!")
     elif(computer==-1 and you==0):
        print("you Lose!")   
     elif(computer==1 and you==-1):
         print("you Lose!") 
     elif(computer==1 and you==0):
        print("you Win!") 
     elif(computer==0 and you==-1):
        print("you Win!") 
     elif(computer==0 and you==1):
        print("you Lose!") 


    
