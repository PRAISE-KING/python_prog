# Exercise 1 — Basic functions (Easy)

# Write a function called multiply_numbers() that:
# - Accepts two numbers.
# - Multiplies them.
# - Returns the answer.
# Test it using 15 and 8.

def multiply_numbers(a, b):
    answer = a * b

    return answer

result = multiply_numbers(15, 8)
print(result)





# Exercise 2 — User authentication (Intermediate)

# Write a function called authenticate_user() that:
# - Accepts a username and password.
# - Checks whether both are provided.
# - Returns "Credentials provided" if both exist.
# - Returns "Missing credentials" otherwise.

def get_user():
    username = input('Set your user name : ')
    password = input('Set your password : ')

    return username, password

def authenticate_user():

    username, password = get_user()

# true and false will not work here because they are boolean and here we dealing with strings etc. insted we use a concept called truthiness, which checks the true or false of a statement in non boolean types
# True and False is explitely used for boolean purposes

    if username and password :
        print('Credentials provided')

    else:
        print('Missing credentials')


authenticate_user()





# *Exercise 3 — args (Intermediate)

# Write a function called calculate_average() that:
# - Accepts any number of numerical arguments.
# - Calculates their average.
# - Returns the result.
# Test it using 10, 20, 30, 40 and 50.

        # *args allows a function to accept multiple positional arguments without specifying how many.
        # *kwargs allows a function to accept multiple key-word arguments without specifying how many.

#         - *args = many positional arguments = tuple.
#         - **kwargs = many keyword arguments = dictionary.
    # in this case we use *args

def calculate_average(*args):
    total = sum(args)
    no_of_items = len(args)

    average = total/no_of_items

    print(average)

calculate_average(2,45,17,100)

#             ****** points to take home ******
#
# def test(*args)	- Collect arguments into a tuple
# len(args)	- Count items in the tuple
# sum(args)	- Add items in the tuple
# print(*args)	- Unpack tuple items when printing





# Exercise 4 — Real-world application (Challenge)

# Build a simple banking program using functions.

# It should have:
# - check_balance()
# - deposit_money()
# - withdraw_money()
# - display_account()
# The program should prevent withdrawals greater than the available balance.



