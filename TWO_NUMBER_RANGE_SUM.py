def calculate_range_sum(num1, num2):
    start = min(num1, num2)
    end = max(num1, num2)
    total = sum(range(start, end + 1))
    return total

print("ENTER TWO VALUES TO KNOW THE SUM OF ALL NUMBERS BETWEEN THEM!!!")
try:
    first_num = int(input("Enter the first number: "))
    second_num = int(input("Enter the second number: "))
    sum_of_range = calculate_range_sum(first_num, second_num)
    num_range = []
    min_number = min(first_num,second_num)
    large_number = max(first_num,second_num)

    for number in range(min_number,large_number +1):
        if number % 1 == 0:
            num_range.append(number)
    len_num_range = len(num_range)

    print(f"The sum of all numbers from {min(first_num, second_num)} to {max(first_num, second_num)} is: {sum_of_range}")
    print(f"There are {len_num_range} numbers in this range :)")
except ValueError:
    print("Invalid input. Please enter valid integers.")