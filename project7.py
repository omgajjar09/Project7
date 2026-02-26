import file_operation as fo
import uuid
import mathematical
import date_time as dt
import time
import random_operation

print("="*30)
print("Welcome to Multi-utility Toolkit")
print("="*30)

while True:
    print("Choose an option:")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operation (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")
    print("="*30)

    choice = int(input("Enter your choice : "))

    if choice == 1:
        Dfirst_time=True
        while True:
            if Dfirst_time:
                print("\nDatetime and Time operations:")
                print("1. Display Current date and time")
                print("2. Calculate difference between two dates/times")
                print("3. Format date into custom format")
                print("4. Stopwatch")
                print("5. Back to Main Menu")
                print("="*25)
            Dfirst_time=False
            dchoice=int(input("Enter your choice :"))
            if dchoice==1:
                dt.current_date()
            elif dchoice==2:
                print("1.Calculate difference between two dates")
                print("2.Calculate difference between two times")
                choice=int(input("Enter your choice: "))
                if choice==1:
                    dt.difference_date()
                elif choice==2:
                    dt.difference_time()
                else:
                    print("\nInvalied Choose")
                    print("="*25)
            elif dchoice==3:
                dt.fromat()
            elif dchoice==4:
                dt.stopwatch()
            elif dchoice==5:
                print("\nReturning to Main Menu.")
                print("="*25)
                break
            else:
                print("\nInvalied choose")
                print("="*25)

    elif choice == 2:
        first_time=True
        while True:
            if first_time:
                print("\nMathematical Operation:")
                print("1. Calculate Factorial")
                print("2. Solve Compound Interest")
                print("3. Back to Main Menu")
            first_time=False
            mchoice=int(input("Enter your choice : "))

            if mchoice==1:
                number=int(input("\nEnter a number: "))
                mathematical.factorial(number)

            elif mchoice==2:
                principal=int(input("\nEnter Principal amount: "))
                interest=int(input("Enter rate of interest (in %): "))
                time=int(input("Enter time (in years): "))
                mathematical.principal(principal,interest,time)

            elif mchoice==3:
                print("\nReturning to Main Menu.")
                print("="*25)
                break
            else:
                print("\nInvalied Choice")
                print("="*25)

    elif choice == 3:
        first_time=True
        while True:
            if first_time:
                print("\nRandom Data Generation:")
                print("1. Generate Random Number")
                print("2. Generate Random List")
                print("3. Create Random Password")
                print("4. Generate Random OTP")
                print("5. Back to Main Menu")
            first_time=False

            choice = int(input("Enter your choice: "))

            if choice == 1:
                random_operation.generate_number()
            elif choice == 2:
                random_operation.generate_list()
            elif choice == 3:
                random_operation.password()
            elif choice == 4:
                random_operation.otp()
            elif choice == 5:
                print("\nReturning to Main Menu...\n")
                print("="*25)
                break
            else:
                print("\nInvalid Choice! Please try again.")
                print("="*25)

    elif choice == 4:
        print("\nGenerate Unique Identifiers:")
        print(f"Generated UUID: {uuid.uuid1()}")
        print("="*25)

    elif choice == 5:
        first_time = False
        while True:
            if not first_time:
                print("\nPlease select an option:")
                print("1. Create New file")
                print("2. Write to a file")
                print("3. Read from a file")
                print("4. Append to a file")
                print("5. Back to Main menu")
            first_time = True

            sub_choice = int(input("Enter Your Choice : "))

            if sub_choice == 1:
                file_name = input("\nEnter file name (with .txt): ")
                fo.create_file(file_name)

            elif sub_choice == 2:
                filename = input("\nEnter file Name (with .txt): ")
                entry = input("Enter data to write: ")
                fo.write_file(filename, entry)

            elif sub_choice == 3:
                filename = input("\nEnter file Name (with .txt): ")
                fo.read_file(filename)

            elif sub_choice == 4:
                filename = input("\nEnter file Name (with .txt): ")
                add = input("Enter append data: ")
                fo.app_file(filename, add)

            elif sub_choice == 5:
                print("\nReturning to Main Menu.")
                print("="*25)
                break

            else:
                print("\nInvalid option.\n")

    elif choice == 6:
        print("\nExplore Module Attributes:")
        module_name = input("Enter module name to explore: ")
    
        try:
            print(f"Available Attributes in {module_name} module:")
            m=__import__(module_name)
            print(dir(m))
            print("=" *25)
    
        except ModuleNotFoundError:
            print("\nModule not available.")
            print("=" *25)
    
    elif choice == 7:
        print("\nExiting Program...")
        print("=" *25)
        break

    else:
        print("\nInvalid Choice\n")
        print("=" *25)
