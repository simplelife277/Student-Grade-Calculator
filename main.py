#Day 2 - student grade calculator

print("=" * 40)
print("   STUDENT GRADE CALCULATOR")
print("=" * 40)

#GET STUDENT NAME
student_name = input("Enter Your Name: ")

#GET MARKS FROM STUDENT in 5 subject
subject1= float(input("Enter your Tamil mark: "))
subject2= float(input("Enter your English mark: "))
subject3= float(input("Enter your Maths mark: "))
subject4= float(input("Enter your Science mark: "))
subject5= float(input("Enter your Social mark: "))

#calculate total and average mark
total = subject1+subject2+subject3+subject4+subject5
average = total/5

#Display total and average
print("-"*10,"Result","-"*10)
if average >= 80:
    print("student name: ",student_name)
    print("Total marks: ",total)
    print("Average marks: ",average)

#Grade calculation
if average >=90:
    grade= "A"
elif average >= 80:
    grade= "B"
elif average >= 70:
    grade= "C"
elif average >= 60:
    grade= "D"
elif average >= 50:
    grade= "F"
else:
    grade= "E"

print("Grade: ",grade)

#pass or fail calculation
if (
    subject1>=35 and
    subject2>=35 and
    subject3>=35 and
    subject4>=35 and
    subject5>=35
):
    print("Result: PASS")
else:
    print("Result: FAIL")
print("="*40)
print("Thankyou for using the Grade Calculator!")