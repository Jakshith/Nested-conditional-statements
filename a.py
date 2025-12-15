#Take input for the student that he can attend the exam or not
medical_cause = input("Did you have a medical course Yes or No: ")
#Take input of the attendence
atten = int(input("Enter the attendence of the student: "))

#Checking the user input predicting output accordingly

if medical_cause == 'Yes': #checking the condition 1
    print("You are allowed")
else:
    if atten>=75: #checking the condition 2
        print("You are allowed")
    else:
        print("You are not allowed")