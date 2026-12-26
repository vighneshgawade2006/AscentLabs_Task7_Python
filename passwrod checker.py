import random
while True:
    print("check password")
    print("make password")
    choice = input("enter choice")
    if choice == "check password":
        p = input("enter password")
        if len(p) >=8 and any(i in "!@#$%^&*" for i in p):
            print("strong password")
        else:
            print("weak password")
    elif choice == "make password":
        n = int(input("Enter password length"))
        characters = input("Enter characters (abc123!@#$%^&*)")
        p = ""
        for i in range(n):
            p = p + random.choice(characters)
        print("new password", p)
    

