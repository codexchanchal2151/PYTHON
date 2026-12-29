raw_numbers = input("Enter numbers separated by space: ").split()
numbers = [int(item) for item in raw_numbers]

if len(numbers) < 2:
    print("Kam se kam 2 numbers chahiye.")
else:
    largest = None
    second_largest = None

    for num in numbers:
        if largest is None or num > largest:
            second_largest = largest
            largest = num
        elif num != largest and (second_largest is None or num > second_largest):
            second_largest = num

    if second_largest is None:
        print("Sab numbers same hain; second largest nahi hai.")
    else:
        print(f"Second largest number: {second_largest}")
