marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]

valid_marks = []

a = 0
b = 0
c = 0
f = 0

for mark in marks:

    if mark < 0 or mark > 100:
        continue

    valid_marks.append(mark)

    if mark >= 80:
        a += 1
    elif mark >= 70:
        b += 1
    elif mark >= 60:
        c += 1
    else:
        f += 1

average = sum(valid_marks) / len(valid_marks)

print("Valid marks:", valid_marks)
print("Grade counts: A =", a,
      "B =", b,
      "C =", c,
      "F =", f)

print(f"Average: {average:.2f}")
print("Highest:", max(valid_marks))
print("Lowest:", min(valid_marks))