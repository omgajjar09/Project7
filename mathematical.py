import math

def factorial(number):
        number=number
        print(f"Factorial :{math.factorial(number)}")
        print("="*25)

def principal(principal,interest,time):
    principal=principal
    interest=interest
    time=time
    amount=principal*(1+interest/100)**time
    compound=amount-principal
    print(f"Compound Interest: {compound}")
    print("="*25)

def __del__():
    pass