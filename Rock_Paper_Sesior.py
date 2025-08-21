import random
import getpass

def UserVsSystem():
    print("Welcome to User vs System Game")
    username = input("Enter User Name: ")
    username = username.capitalize()
    userpoint = 0
    systempoint = 0
    while True:
        systemoption = random.randint(1,3)
        useroption=input(f"\n 1 = Rock \n 2 = Paper \n 3 = Scissors \n 0 = Exit \nEnter {username}'s Option: ")
        useroption = useroption.strip()
        if(systemoption == 1):
            if(useroption == "1"):
                print(f"{username} chose Rock and System chose Rock. It's a tie!")
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "2"):
                print(f"{username} chose Paper and System chose Rock. {username} Win!")
                userpoint = userpoint+1
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "3"):
                print(f"{username} chose Scissors and System chose Rock. System Win!")
                systempoint = systempoint+1
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "0"):
                print(f"Thank you for playing! \n\t Exiting from {username} VS System Mode\n")
                print(f"FINAL SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
                break
            else:
                print("Invalid Option. Try Again!")
        elif(systemoption == 2):
            if(useroption == "1"):
                print(f"{username} chose Rock and System chose Paper. System Win! ")
                systempoint = systempoint+1
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "2"):
                print(f"{username} chose Paper and System chose Rock. It's a tie! ")
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "3"):
                print(f"{username} chose Scissors and System chose Rock. You Win!")
                userpoint = userpoint+1
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "0"):
                print(f"Thank you for playing! \n\t Exiting from {username} VS System Mode\n")
                print(f"FINAL SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
                break
            else:
                print("Invalid Option. Try Again!")
        elif(systemoption == 3):
            if(useroption == "1"):
                print(f"{username} chose Rock and System chose Scissior. You Win!")
                userpoint = userpoint+1
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
            elif(useroption == "2"):
                print(f"{username} chose Paper and System chose Scissior. System Win!")
                systempoint = systempoint+1
                print(f"SCORE: {username.capitalize()}:{userpoint+1}   SYSTEM:{systempoint}")
            elif(useroption == "3"):
                print(f"{username} chose Scissors and System chose Scissior. It's a tie!")
                print(f"SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint+1}")
            elif(useroption == "0"):
                print(f"FINAL SCORE: {username.capitalize()}:{userpoint}   SYSTEM:{systempoint}")
                print(f"Thank you for playing! \n\t Exiting from {username} VS System Mode\n")
                break
            else:
                print("Invalid Option. Try Again!")
        else:
            pass

# USER VS USER
def UserVsUser():
    print("Welcome to User vs User Game")
    useronename = input("Enter User1 Name: ")
    useronename = useronename.capitalize()
    usertwoname = input("Enter User2 Name: ")
    usertwoname = usertwoname.capitalize()
    useronepoint = 0
    usertwopoint = 0
    while useronename:
        useroneoption = getpass.getpass(f"\n 1 = Rock \n 2 = Paper \n 3 = Scissors \n 0 = Exit \nEnter {useronename}'s Option: ")
        useroneoption = useroneoption.strip()
        usertwooption = getpass.getpass(f"\n 1 = Rock \n 2 = Paper \n 3 = Scissors \n 0 = Exit \nEnter {usertwoname}'s Option: ")
        usertwooption = usertwooption.strip()
        
        if(useroneoption == "1"):
            if(usertwooption == "1"):
                print(f"{useronename} chose Rock and {usertwoname} chose Rock. It's a tie!")
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
                
            elif(usertwooption == "2"):
                print(f"{useronename} chose Rock and {usertwoname} chose Paper. {usertwoname} Win!")
                usertwopoint = usertwopoint+1
                print(f"SCORE: {usertwoname}:{usertwopoint}  ||  {useronename}:{useronepoint}")
            elif(usertwooption == "3"):
                print(f"{useronename} chose Rock and {useronename} chose Scissors. {useronename} Win!")
                useronepoint = useronepoint+1
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            elif(usertwooption == "0"):
                print(f"FINAL SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
                print(f"Thank you for playing! \n\t Exiting from User VS User Mode\n")
                break
            else:
                print(f"Invalid Option {usertwoname}. Try Again!")
                
        elif(useroneoption == "2"):
            if(usertwooption == "1"):
                print(f"{useronename} chose Paper and {usertwoname} chose Rock. {useronename} Win!")
                useronepoint = useronepoint+1
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            elif(usertwooption == "2"):
                print(f"{useronename} chose Paper and {usertwoname} chose Paper. It's Tie!!")
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            elif(usertwooption == "3"):
                print(f"{useronename} chose Paper and {usertwoname} chose Scissors. {usertwoname} Win!")
                usertwopoint = usertwopoint+1
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            elif(usertwooption == "0"):
                print(f"Thank you for playing! \n\t Exiting from User VS User Mode\n")
                print(f"FINAL SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
                break
            else:
                print(f"Invalid Option {usertwoname}. Try Again!")
                
        elif(useroneoption == "3"):
            if(usertwooption == "1"):
                print(f"{useronename} chose Scissors and {usertwoname} chose Rock. {usertwoname} Win!")
                usertwopoint = usertwopoint+1
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            
            elif(usertwooption == "2"):
                print(f"{useronename} chose Scissors and {usertwoname} chose Paper. {useronename} Win!")
                useronepoint = useronepoint+1
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            
            elif(usertwooption == "3"):
                print(f"{useronename} chose Scissors and {usertwoname} chose Scissors. It's tie!")
                print(f"SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            
            elif(usertwooption == "0"):
                print(f"FINAL SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
                print(f"Thank you for playing! \n\t Exiting from User VS User Mode\n")
                break
            
            else:
                print(f"Invalid Option {usertwoname}. Try Again!")
        elif(useroneoption == "0"):
            print(f"FINAL SCORE: {useronename}:{useronepoint}  ||  {usertwoname}:{usertwopoint}")
            print(f"Thank you for playing! \n\t Exiting from User1:{useronename} VS User2:{usertwoname} Mode")
            break
        else:
            print(f"Invalid Option {useronename}. Try Again!")

# FOR CHOSSEING GAME OPTION
while True:
    try:
        runoption = input("\n 1 = User VS User \n 2 = User VS System \n 0 = Exit \nWhich Mode Of Game You Want To Play: ")
        if runoption == "0":
            print("Thank you for playing!")
            break
        elif runoption == "1":
            UserVsUser()
        elif runoption == "2":
            UserVsSystem()
        else:
            print("Invalid Option. Try Again!")
    except FileNotFoundError:
            print("Sonething went wrong !")