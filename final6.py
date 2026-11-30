def student_result(name, *marks):
    if len(marks)== 0:
        print("No marks provided")
        return None
    total= sum(marks)
    avg = total/len(marks)
    if avg < 50:
        status = "Fail"
    else:
        status = "Pass"
    result= {
        "Name": name,
        "Total": total,
        "Average": avg,
        "Status": status
        }
    return result
print(student_result("Amina", 70, 80, 75))
print(student_result("Maya", 45, 38, 51, 42))
print(student_result("Nora"))