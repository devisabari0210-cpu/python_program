a=int(input("Enter the year:"))
if((a%400)==0)or((a%4)==0)and((a%100)!=0):
    print("The given year is leap year")
else:
    print("The given year is not a leap year")