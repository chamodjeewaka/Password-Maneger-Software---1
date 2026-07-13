import string
import random

CAPITAL_LETTERS = list(string.ascii_uppercase)  #List of capital letters (A-Z)
SIMPLE_LETTERS = list(string.ascii_lowercase)  #List of simple letters (a-z)
SPECIAL_CHARACTERS = list(string.punctuation)  #List of special characters (!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~)
NUMBERS = list(string.digits)

class genarate_password():
    def __init__(self):
        self.crete_password()

    def crete_password(self):
        char = []
        for i in range(3):  #Randomly taken capital
            char.append(random.choice(CAPITAL_LETTERS))
        for i in range(2):  #Randomly taken simple
            char.append(random.choice(SIMPLE_LETTERS))
        for i in range(3):  #randomly taken char
            char.append(random.choice(SPECIAL_CHARACTERS))
        for i in range(2):  #Randomly taken numbers
            char.append(random.choice(NUMBERS))
        random.shuffle(char)
        password = "".join(char)  #Making the list to a string
        return password

