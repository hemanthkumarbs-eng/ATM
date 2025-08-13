from _datetime import datetime

pin = 1234
bal = 1000
transaction = []

while True:
    print("\nWELCOME TO ABC BANK\n")
    print("<<<INSERT CARD HERE >>>")
    inserted = int(input("1 - yes, 0 - no : "))
    if inserted == 1  :
        userpin = int(input("Enter the Pin : "))
        if userpin == pin :
            print('''Select the Language :
                1.English
                2.Hindi''')
            languages = int(input('Select any Lang: '))

            print(''' 
            1.Deposit
            2.Withdraw
            3.Balance check / Mini Statement 
            4.PIN change
            ''')
            options = int(input("Select any above options : "))
            if options == 1:
                amount = int(input('''Insert the Amount to be Deposit :'''))
                if amount % 100 == 0:
                    print("Cash has been updated : ")
                    bal += amount
                    print(bal)
                    transaction.append(amount)
                else:
                    print("<<<INVALID CASH / FEED ONLY MULTIPLES OF HUNDREDS>>>")
            elif options == 2:
                amount = int(input("Enter the amount "))
                if amount<bal and amount % 100 == 0:
                    print("<<Collect Cash>>")
                    bal -= amount
                    transaction.append(-amount)
                    print("remaining bal", bal)
                else:
                    print("<<<NO BALANCE/CASH IS NOT AVALIABLE>>>")
            elif options == 3:
                datetime = datetime.now()
                date = datetime.strftime('%d/%m/%Y')
                time = datetime.strftime('%I:%M:%p')

                print(f'''
                          ABC BANK OF INDIA
                                   
        DATE:{date}                               TIME:{time}
        
TRANSACTION :         
            
                 ''')
                for transaction in transaction:
                    print(transaction)
                print("Balance : ", bal)

            elif options == 4:
                oldpin = int(input("Enter your old pin : "))
                if oldpin  == pin:
                    newpin = int(input("enter your new pin : "))
                    pin = newpin
                    print("<<<Your PIN has been changed >>>")
                else:
                    print('Invalid Pin/Try Again ')
            else:
                print("You've selected invalid options")