while True:
    try:
        age=int(input("Enter your current age: "))
        if age<0 and age>100:
            print("Please do input a valid age!")
            continue
        if age%2==0:
            print("Your age is an even number!!")
        else:
            print("Your age is an odd number!!")
    except ValueError:
        print("Please do enter a numerical value!")