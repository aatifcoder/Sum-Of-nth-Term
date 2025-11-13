num = int(input("Enter a number : "))
sum = 0

for i in range(1, num + 1):
    print(f"Adding {i} to the sum.")
    sum += i
    print(f"Current sum is : {sum}")