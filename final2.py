n = int(input("Enter a positive number: "))
if n <= 0:
    print("Invalid input")
else:
    even_sum=0
    odd_count=0
    total=0
    divisible=0

    for i in range(1,n+1):
        total += i
        if i%2==0:
            even_sum += i
        else:
            odd_count +=1
        if i%3 == 0 and i%5 == 0:
            divisible += i
    avg= total/n
    
    print(f"Sum of even numbers: {even_sum}")
    print(f"Number of odd numbers: {odd_count}")
    print(f"Sum of numbers divisible by both 3 and 5: {divisible}")
    print("Average: ",avg)



