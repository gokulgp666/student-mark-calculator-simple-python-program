name=input("Enter your name:")
tamil=int(input("Enter the tamil mark:"))
english=int(input("Enter the english mark:"))
maths=int(input("Enter the maths mark:"))
science=int(input("Enter the science mark:"))
social=int(input("Enter the social mark:"))
total=tamil+english+maths+science+social
average=total/5
# if else process
if average>=90:
    print("Grade A+")    
elif average>=80:
    print("Grade A")
elif average>=70:
    print("Grade B")
elif average>=60:
    print("Grade D")
else:
    print("Grade E")
# printing the result
print("Name:",name)
print("total marks:",total)
print("average marks:",average)
print("Grade:",grade="")
