def analyse_marks(marks):
    highest = max(marks)
    lowest = min(marks)
    avg = (sum(marks)/len(marks))
    passed = 0
    failed = 0
    for i in marks:
        if i<50:
            failed += 1
        else:
            passed += 1
    return highest, lowest , avg , passed , failed
student_marks = [78, 45, 82, 39, 67, 50, 91]
highest, lowest , avg , passed , failed = analyse_marks(student_marks)
print ("highest marks: ",highest)
print ("lowest marks: ",lowest)
print (f"average marks: {avg:.2f}")
print ("passed students: ",passed)
print("failed students: ",failed)


