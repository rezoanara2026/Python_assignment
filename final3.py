numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18]
non_negative = []
unique = []
even_sum = 0
count = 0

for i in numbers:
    if i < 0:
        count+=1
        continue
    else:
        non_negative.append(i)
        if i not in unique:
            unique.append(i)
        if i%2 ==0:
            even_sum += i
selected = numbers[1:8:2]
print(non_negative)
print(unique)
print("Sum of all  even non-negative numbers: ",even_sum)
print("Count of negative nymbers: ",count)
print(selected)

        
