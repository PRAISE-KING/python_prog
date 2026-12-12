
def set_credentials():
    password = input('set your password please : ')
    username = input('set your username please : ')

    print('''
    set successfully, 
    you are required to login with the credentials you just set

    Loging you out ... \n\n
    ''')

    return password, username

def login_authentication_checker():

# getting the registered credentials ==> this is called tuple unpacking
    password, username = set_credentials()

    login_attempts = 0
    while login_attempts < 3:

        print(' *** LOGIN PLEASE ***\n\n')

        # getting user to login 
        pass_word = input('password : ')
        user_name = input('username : ')

        # comparing the credentials
        if pass_word == password and user_name == username :
            print('\n login successful, enjoy your stay')
            break
        else :
            print('''\n
            login unsuccessful 
            please check your credentials and try again
            ''')
            continue


# starting the application
login_authentication_checker()