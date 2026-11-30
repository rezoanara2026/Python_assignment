mark = int(input("Enter the mark: "))
if mark<0 or mark>100:
    print("Invalid")
else:
    if mark>=80:
        grade="A"
    elif mark>=70:
        grade="B"           
    elif mark>=60:
        grade="C"
    elif mark>=50:
        grade="D"         
    else:
        grade="F"

print(f"Grade: {grade}")

if mark<50:
    print("Result:Fail")
else:
    print("Result:Pass")



     