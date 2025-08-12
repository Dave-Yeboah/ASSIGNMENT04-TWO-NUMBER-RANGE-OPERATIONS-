def calculate_range_odd (num1,num2):
    begin = min(num1,num2)
    stop = max(num1,num2)
    odd_nums = []
    for number in range(begin,stop + 1):
        if number % 2 == 1:
            odd_nums.append(number)
    return odd_nums

print("ENTER VALUES TO SEE ALL ODD NUMBERS BETWEEN THEM!!!")
try:
    first_num = int(input("Enter your first value: "))
    second_num = int(input("Enter your second value: "))
    odd_numbers = calculate_range_odd(first_num,second_num)
    len_odd_numbers = len(odd_numbers)
    print(f"All odd numbers between {first_num} and {second_num} is: {odd_numbers}")
    print(f"There are {len_odd_numbers} of this in total :)")
except ValueError:
    print("Invalid, try again later :(")
