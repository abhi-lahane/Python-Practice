import random
cum_num = random.randrange(1,101)
user_num = int(input("Enter your Number between 1 to 100-- : "))

if user_num > cum_num:
    print("computer number is ",cum_num)
    print("Your guess number is high !")

elif cum_num > user_num:
    print("computer number is ",cum_num)
    print("your guess number is low !")

else:
    print("computer number is ",cum_num)
    print("you guess number is right")