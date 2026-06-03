import json
import random
import string
from pathlib import Path

class Bank:
    database = "database.json"
    data = []

    if Path(database).exists():
        with open(database) as fs:
            data = json.loads(fs.read())

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=8)
        num = random.choices(string.digits,k=4)
        acc = alpha + num
        random.shuffle(acc)
        return "".join(acc)


    def create_user(self):
        info = {

            "Name" : input("Tell user Name :- "),
            "Age"  : int(input("Tell user Age:- ")),
            "Email" :input("Tell user Email :- "),
            "AccountNo" : Bank.__accountgenerate(),
            "Pin" : int(input("Tell user Pin:- ")),
            "Balance" : 0
        }

        if info['Age'] < 12 or len(str(info['Pin'])) != 4:
            print("Sorry cannot create account")

        else:
            Bank.data.append(info)   
            Bank.__update() 

    def  depositing_money(self):
        accno = input("Tell  your account number :- ")
        pin = int(input("Tell your pin :- "))

        userdata = [i for i in Bank.data if i["AccountNo"] == accno and i["Pin"] == pin]

        if userdata == False:
            print("Sorry no such user exist")

        else:
            amount = int(input("Money :- "))
            userdata[0]['Balance']  += amount   
            bank.__update()
            print("Blance added successfully")

    def withdrawing_money(self):
        accno = input("Tell  your account number :- ")
        pin = int(input("Tell your pin :- "))

        userdata = [i for i in Bank.data if i["AccountNo"] == accno and i["Pin"] == pin]

        if userdata == False:
            print("Sorry no such user exist")
        else:
            amount = int(input("Tell withdrawing Money :- "))

            if   amount > userdata[0]['Balance']:
                print("Insufficien balnce")

            else:    
                userdata[0]['Balance']  -= amount   
                bank.__update()
                print("Blance withdrawing successfully")        

    def show_details(self):
        accno = input("Tell  your account number :- ")
        pin = int(input("Tell your pin :- "))   

        userdata = [i for i in Bank.data if i["AccountNo"] == accno and i["Pin"] == pin]

        if not userdata:
            print("No data found")
        else :    
            for i in userdata[0]:
                print(f"{i} - {userdata[0][i]}")


    def update_details(self):
        accno = input("Tell  your account number :- ")
        pin = int(input("Tell your pin :- "))    

        userdata = [i for i in Bank.data if i["AccountNo"] == accno and i["Pin"] == pin]

        if userdata == False:
            print("No user found")

        else:
            print("You can not change bankbalnce account number and age")   

            new_data = {
                "Name" : input("Tell your new Name or press enter to skip. :- "),
                "Email" :input("Tell your Email or press enter to skip :- "),
                "Pin" : int(input("Tell your Pin or press enter to skip  :- "))
            }               

        if userdata['Name'] == "":
            new_data['Name'] = userdata[0]['Name']

        if userdata['Email']  =="":
            new_data['Email'] = userdata[0]['Email']   

        if userdata['Pin']  =="":
            new_data['Pin'] = str(userdata[0]['Pin'])       

        for i in userdata[0]:
            if i in new_data and i != 'Pin':
                userdata[0][i] = new_data[i]

            if i == "Pin":
                userdata[0][i] = int(new_data[i])

        Bank.__update()
            
    def delete_account(self):
        accno = input("Tell  your account number :- ")
        pin = int(input("Tell your pin :- "))    

        userdata = [i for i in Bank.data if i["AccountNo"] == accno and i["Pin"] == pin]

        if userdata == False:
            print("No user found")

        else:
            print("Are you sure you want to delete ")
            check = input('press y (yes) or N (no):-')     

            if check == "y":
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)

                Bank.__update()

bank = Bank()

while True:
        
    print("Press 1 for creating a account")
    print("Press 2 for depositing money")
    print("Press 3 for withdrawing money")
    print("Press 4 for details of user")
    print("Press 5 for updating users details")
    print("Press 6 for deleting user")
    print("Press 0 to exit")

    res = int(input("tell your response :- "))

    if res == 1:
        bank.create_user()

    elif res == 2:
        bank.depositing_money()

    elif res == 3:
        bank.withdrawing_money()

    elif res == 4:
        bank.show_details()

    elif res == 5:
        bank.update_details()

    elif res == 6:
        bank.delete_account()    

    elif res == 0:
        break
    else:
        print("Invalid input")     


