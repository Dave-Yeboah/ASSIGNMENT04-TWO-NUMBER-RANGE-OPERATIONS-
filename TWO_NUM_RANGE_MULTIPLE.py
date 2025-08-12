def calculate_range_multiple (num1,num2):
    begin = min(num1,num2)
    stop = max (num1,num2)
    import math
    total = math.prod(range(begin,stop + 1))
    return total

try:
    first_num = int(input("Enter your first value: "))
    second_num = int(input("Enter your second value: "))
    multiplication_result = calculate_range_multiple(first_num,second_num)
    num_range = []
    min_number = min(first_num,second_num)
    large_number = max(first_num,second_num)

    for number in range(min_number,large_number +1):
        if number % 1 == 0:
            num_range.append(number)
    len_num_range = len(num_range)

    print (f"The multiplication of values between {first_num} and {second_num} is: {multiplication_result}")
    print(f"There are {len_num_range} numbers in this range :)")
except ValueError:
    print("Invalid values entered!!! Enter a valid integer")
        