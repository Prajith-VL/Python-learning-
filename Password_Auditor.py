def password_strength(password):
    obvious=["123456","123456789","987654","111111","abcdef","qwerty","asdfgh","zxcvbn","1qaz2wsx","!@#$%^"]
    reason = []
    if password.lower() in obvious:
        reason.append("Weak : obvious password") 
    
    n = len(password)
    if n < 8:
        reason.append("Weak : password length less than 8") 
    
    LC = False
    UP = False
    NUM = False
    S = False

    for i in password :
        if i.isspace():
            reason.append("Weak : password contains whitespace")
        elif i.islower():
            LC = True
        elif i.isupper():
            UP = True
        elif i.isdigit():
            NUM = True
        else:
            S = True

    if LC and UP and NUM and S and n >= 12:
        reason.append("Strong : strong password")
        return reason 
    elif LC and UP and NUM and S and n >= 8:
        reason.append("Meadium : moderate password becauselength is between 8 and 12")
        return reason 
    else:
        if not LC:
            reason.append("Weak : does not contain a lowercase letter")
        if not UP:
            reason.append("Weak : does not contain an uppercase letter")
        if not NUM:
            reason.append("Weak : does not contain a number")
        if not S:
            reason.append("Weak :does not contain a special character")
        return reason 

print("Password Auditor: Enter your password to check its strength (or type 'q' to quit).\n")

while True:
    password = input("Enter your password: ")
    if password.lower() == 'q':
        print("Exiting the password auditor.")
        break
    reason = password_strength(password)
    print(f"Password : {password}")
    for r in reason:
        print(f"{r}")