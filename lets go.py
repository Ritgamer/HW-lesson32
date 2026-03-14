def check_number():
    num = int(input("Enter your number : "))

    if num >= 0:
        print("Number +ve")
    else:
        print("Number -ve")

    if num != -1:
        check_number()

check_number()