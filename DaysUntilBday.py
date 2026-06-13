from datetime import date, timedelta

today=date.today()

specific_date=input("Enter birth date in format DD-MM: ")
day, month=specific_date.split("-")
Bday_date=date(today.year, int(month), int(day))

if( int( month)<today.month):
    Bday_date=date(today.year+1, int(month), int(day))

if(today==Bday_date):
    print("🎉Happy Birthday!🎉") 
else:
    days_left=(Bday_date-today).days
    print(f"Your birthday is in {days_left} days.")       
