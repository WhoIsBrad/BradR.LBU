Mode = input("Practice overview please select an option \n 1.Multi-Purpose calculator \n 2.Shopping List \n 3.Test Score Checker")
if Mode == "1":
    Another = True
    while Another == True:
        print("Rando Calc select an option using the number key \n 1.Feet to meters \n 2.Meters to feet \n 3.Inches to feet \n 4. KG to lbs \n 5. lbs to KG \n")
        Select = input("Option : ")
        if Select != "":
            Continue = True
            if Select == "1":
                Continue = True
                while Continue == True:
                    Data = int(input("Enter the ammount of Feet you want converted \n"))
                    Result = (Data * 0.3048)
                    print(f"Your result is : {Result} meters")
                    Finished = input("Would you like to preform another calculation with this formula ? \n Please select yes/no ")
                    if Finished == "no" or Finished == "No":
                        Continue = False
                    else:
                        Continue = True
            
            
        
            elif Select == "2":
                while Continue == True:
                    Data = int(input("Enter the ammount of Meters you want converted \n"))
                    Result = Data * 3.28084
                    print(f"Your result is : {Result} feet")
                    Finished = input("Would you like to preform another calculation with this formula ? \n Please select yes/no ")
                    if Finished == "no" or Finished == "No":
                        Continue = False
                    else:
                        Continue = True
        
            elif Select == "3":
                while Continue == True:
                    Data = input("Enter the ammount of Inches you want converted \n")
                    Result = Data * 0.0833333
                    print(f"Your result is : {Result} Inches")
                    Finished = input("Would you like to preform another calculation with this formula ? \n Please select yes/no ")
                    if Finished == "no" or Finished == "No":
                        Continue = False
                    else:
                        Continue = True
        
            elif Select == "4":
                while Continue == True:
                    Data = input("Enter the ammount of KG you want converted \n")
                    Result = Data * 2.20462
                    print(f"Your result is : {Result} KG ")
                    Finished = input("Would you like to preform another calculation with this formula ? \n Please select yes/no ")
                    if Finished == "no" or Finished == "No":
                        Continue = False
                    else:
                        Continue = True
        
            elif Select == "5":
                while Continue == True:
                    Data = input("Enter the ammount of lbs you want converted \n")
                    Result = Data * 0.453592
                    print(f"Your result is : {Result} lbs ")
                    Finished = input("Would you like to preform another calculation with this formula ? \n Please select yes/no ")
                    if Finished == "no" or Finished == "No":
                        Continue = False
                    else:
                        Continue = True
            
        
            else:   
                print("Please enter a number within the range of given options")
        else:
            print("please select a key")
        Repeat = input("Preform a different calculation \n Please select yes/no ")
        if Repeat == "no" or Repeat == "No":
            Another = False
        elif Repeat == "yes" or Repeat == "Yes":
            Another = True
        else:
            print("Invalid option")
    

elif Mode == "2":
    Shopping = []
    Another = True
    while Another == True:
        Item = input("Add an item to your shopping list \n")
        Shopping.append(Item)
        print("Your shopping list contains : ")
        for i in Shopping:
            print(i)
        Check = False
        while Check == False:
            Repeat = input("Add another item ? \n Please select yes/no ")
            if Repeat == "no" or Repeat == "No":
                Another = False
                Check = True
            elif Repeat == "yes" or Repeat == "Yes":
                Another = True
                Check = True
            else:
                print("Invalid option")

elif Mode == "3":   
    Scores = []
    Another = True
    while Another == True:
        Name = input("Enter the name of the student \n")
        Score = int(input("Enter the students test score \n"))
        if Score > 100 or Score < 0:
            print("Invalid score please enter a score between 0 and 100")
        elif Score >= 90:
            Grade = "A+"
            Scores.append((Name, Score, Grade))
        elif Score >= 80:
            Grade = "A"
            Scores.append((Name, Score, Grade))
        elif Score >= 65:
            Grade = "B"
            Scores.append((Name, Score, Grade))
        elif Score >= 50:
            Grade = "C"
            Scores.append((Name, Score, Grade))
        elif Score >= 35:
            Grade = "D"
            Scores.append((Name, Score, Grade))
        elif Score < 35:
            Grade = "F"
            Scores.append((Name, Score, Grade))
        Check = input("Would you like to enter another score ? \n Please select yes/no ")
        if Check == "no" or Check == "No":
            Another = False
            print("Here are the scores you entered : ")
            for i in Scores:
                print(i)
        elif Check == "yes" or Check == "Yes":
            Another = True
        else:
            print("Invalid option")
            
    

