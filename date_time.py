from datetime import datetime 
import time

def current_date():
    now=datetime.now()
    print(f"\nCurrent Date and Time :{now}")
    print("="*25)

def difference_date():
    date1=input("\nEnter the first date (YYYY-MM-DD) :")
    date2=input("Enter the second date (YYYY-MM-DD) :")
    
    d1=datetime.strptime(date1, "%Y-%m-%d").date()
    d2=datetime.strptime(date2, "%Y-%m-%d").date()
    new_date=d1-d2
    print(f"Difference Date: {new_date.days} days") 
    print("="*25)

def difference_time():
    time1=input("\nEnter the first Time (HH:MM:SS): ")
    time2=input("Enter the second Time (HH:MM:SS): ")
    
    t1=datetime.strptime(time1, "%H:%M:%S")
    t2=datetime.strptime(time2, "%H:%M:%S")
    diff_time=t1-t2
    print(f"Difference Time: {diff_time}") 
    print("="*25)

def fromat():
    date=input("Enter a date (YYYY-MM-DD): ")
    fromat=input("Enter a Fromat like( %d/%m/%Y): ")
    df=datetime.strptime(date, "%Y-%m-%d")
    print("Date Fromated :",df.strftime(fromat))
    print("="*25)

def stopwatch():
    input("Press ENTER to start the stopwatch...")
    start_time = time.time()   
    input("Press ENTER to stop the stopwatch...")
    end_time = time.time()     
    elapsed_time = end_time - start_time
    h, rem=divmod(int(elapsed_time),3600)
    m, s=divmod(rem,60)
    print(f"\nElapsed Time: {h}H:{m}M:{s}S ({elapsed_time:.2f} seconds)")
    print("="*25)

def __del__():
    pass
