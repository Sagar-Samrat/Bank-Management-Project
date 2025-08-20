import json
import random
import string
from pathlib import Path



class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())

        else:
            print("no such file exist")

    except Exception as err:
        print(f"an exception occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)


    def Createaccount(self):
        info = {
            "Name" : input("Tell your name :- "),
            "Age" : int(input("Tell your age :- ")),
            "Email" : input("Tell your email :- "),
            "Pin" : int(input("Tell you Pin :- ")),
            "accountNo." : Bank.__accountgenerate(),
            "Balance" : 0
        }

        if info['Age'] < 18 or len(str(info['Pin'])) != 4:
            print("Sorry you cannot create your account")
        else:
            print("account has been created successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note down your account number")

            Bank.data.append(info)
            Bank.__update()

    def depositmoney(self):
        accnumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin aswell :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['Pin'] == pin]

        if userdata == False:
            print("sorry no data found")

        else:
            amount = int(input("How much you want to deposit :- "))
            if amount > 10000 or amount < 0:
                print("sorry the amount is too much you can deposit below 10000")

            else:
                userdata[0]['Balance'] += amount
                Bank.__update()
                print("Amount deposited successfully")

    
    def withdrawmoney(self):
        accnumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin aswell :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['Pin'] == pin]

        if userdata == False:
            print("sorry no data found")

        else:
            amount = int(input("How much you want to withdraw :- "))
            if userdata[0]['Balance'] < amount:
                print("sorry you don't have that much money")

            else:
                userdata[0]['Balance'] -= amount
                Bank.__update()
                print("Amount withdrew successfully")

    def showdetails(self):
        accnumber = input("Please tell your account number :- ")
        pin = int(input("Please tell your pin aswell :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['Pin'] == pin]

        print("your information are \n\n\n")

        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")


    def updatedetails(self):
        accnumber = input("Please tell your account number :- ")
        Pin = int(input("Please tell your pin aswell :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['Pin'] == Pin]

        if userdata == False:
            print("no such user found")

        else:
            print("You cannot change the age, account number, balance")

            print("Fill the details for change or leave it empty if no change")

            newdata = {
                "Name" : input("Please tell New name or press enter : "),
                "Email" : input("Please tell your new Email or press enter to skip : "),
                "Pin" : input("enter new Pin or press enter to skip : ")
            }

            if newdata["Name"] == "":
                newdata["Name"] == userdata[0]["Name"]
            if newdata["Email"] == "":
                newdata["Email"] == userdata[0]["Email"]
            if newdata["Pin"] == "":
                newdata["Pin"] == userdata[0]["Pin"]
            
            newdata['Age'] = userdata[0]['Age']

            newdata['accountNo.'] = userdata[0]['accountNo.']

            newdata['Balance'] = userdata[0]['Balance']

            if type(newdata['Pin']) == str:
                newdata['Pin'] = int(newdata['Pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("details updated successfully")

    def Delete(self):
        accnumber = input("Please tell your account number :- ")
        Pin = int(input("Please tell your pin aswell :- "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['Pin'] == Pin]

        if userdata == False:
            print("sorry no such data exist")
        else:
            check = input("Press y if you actually want to delete the account or press n :- ")

            if check == 'n' or check == 'N':
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account deleted successfully")
                Bank.__update()


user = Bank()
print("Press 1 for creating an account")
print("Press 2 for Depositing the money in the bank")
print("Press 3 for withdrawing the money")
print("Press 4 for Details")
print("Press 5 for updating the Details")
print("Press 6 for deleting your account")

check = int(input("tell your response :- "))

if check == 1:
    user.Createaccount()

if check == 2:
    user.depositmoney()

if check == 3:
    user.withdrawmoney()

if check == 4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check == 6:
    user.Delete()