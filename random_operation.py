import random

def generate_number():
    try:
        a = int(input("Enter the start range : "))
        b = int(input("Enter the end range : "))
        print("\nRandom Numbers : ", random.randint(a, b))
        print("="*25)
    except:
        print("\nInvalid Input!")
        print("="*25)

def generate_list():
    try:
        sz = int(input("Enter the size of list : "))
        a = int(input("Enter the start range : "))
        b = int(input("Enter the end range : "))
        print("\nrandom List : ", [random.randint(a, b) for _ in range(sz)])
        print("="*25)
    except:
        print("\nInvalid Input!")
        print("="*25)

def password():
    try:
        ln = int(input("Enter the length of password : "))
        if ln <= 0:
            print("Password Length Must be Greater than 0.")
            return
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*-_?"
        pw = "".join(random.choice(chars) for _ in range(ln))
        print("\nRandom Password :", pw)
        print("="*25)
    except:
        print("\nInvalid input! Please enter a valid number.")
        print("="*25)

def otp():
    otp = random.randint(100000, 999999)
    print(f"\nGenerated OTP: {otp}")
    print("="*25)

def __del__():
    pass
