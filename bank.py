# Exercise 4 — Real-world application (Challenge)

# Build a simple banking program using functions.

# It should have:
# - check_balance()
# - deposit_money()
# - withdraw_money()
# - display_account()
# The program should prevent withdrawals greater than the available balance.

import random

users = {}

def create_bank_account():
    account_id = int(input('Your id number please : '))
    account_name = input('Your name please : ')
    account_email = input('Your email please : ')
    account_password = input('Your password please : ')

    print('\nPlease wait as we process your details...\n')

    return account_id, account_name, account_email, account_password

def assign_account_number():

        # using tuple unpacking method to unpack account details from create_bank_account function to this function
    account_id, account_name, account_email, account_password = create_bank_account()

        # we check the availability of the account details with the truthiness method
    if account_id and account_name and account_email and account_password:
        account_number = random.randint(1000000000, 99999999999)

            # Store the user's account details in the users dictionary.
            # account_number is the KEY used to identify the user.
            # The value is another dictionary containing the user's information.
        users[account_number] = {
            'id' : account_id,
            'name' : account_name,
            'email' : account_email,
            'password' : account_password
        }


        print(f'''
        Your account number is : {account_number} 
        Use it to access your bank account services 
        Thank you {account_name} for banking with us\n\n''')
    else:
        print('missing details')

    return account_number

assign_account_number()

def display_account():
    account_balance = 0



