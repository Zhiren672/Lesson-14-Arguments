def posnegnum(number):
    if number > 0:
        print("The number is positive",number)
    elif number < 0:
        print("The number is negative",number)
    else:
        print("The number is 0",number)

number = int(input("Enter your number to check if its positive or negeative or 0:   "))

posnegnum(number)