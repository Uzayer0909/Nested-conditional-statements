medical_cause=input("did you have a medical cause Y or N:")


attendance = int(input("Enter attendance of the student:"))



if medical_cause == 'Y':
    print("You are allowed")
else:
    if attendance>=65:
        print("Allowed")
    else:
        print("Not allowed")