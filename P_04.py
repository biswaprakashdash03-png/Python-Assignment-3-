sum = 0
for num in range(11,20):
    unit = num % 10
    if num % 2 == 0:
        sum = sum + unit
        print("sum of even number:", sum)