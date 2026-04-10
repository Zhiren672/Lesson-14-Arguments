def cube(number):
    return number*number*number


def by_three(number):
    if number %3 == 0:
        return cube(number)
    else:
        return False
no= int(input("Enter a number that can be divided by 3:   "))
print(by_three(no))