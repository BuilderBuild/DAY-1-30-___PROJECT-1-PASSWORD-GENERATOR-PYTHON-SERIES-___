#importing all the needed modules
import random #for random functions
import string #for using string commands

def generate_random_string(length): #defining th efunction to create the password
    letters = string.ascii_letters #taking all the letters i.e from 'a-z' then 'A-Z'
    random_string = ""
    for i in range(length):
        random_string +=random.choice(letters)
    return random_string


if(__name__ == "__main__"):
    length = int(input("Enter the length of the random string: "))
    random_string = generate_random_string(length)
    print("Generated random string:", random_string)

