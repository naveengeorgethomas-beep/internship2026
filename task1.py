subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
total = subject1 + subject2 + subject3
print(total)
if total > 40:
    print("Status: PASS")
else:
    print("Status: FAIL")