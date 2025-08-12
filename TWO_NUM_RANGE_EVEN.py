
def calculate_range_even(num1,num2):
    begin = min(num1,num2)
    stop = max(num1,num2)
    even_nums = []
    for number in range(begin,stop +1):
        if number % 2 == 0:
            even_nums.append(number)
    return even_nums

print("ENTER VALUES TO KNOW THE EVEN NUMBERS BETWEEN THOSE VALUES!!!")
try:
    first_num = int(input("Enter your first number: "))
    second_num = int(input("Enter your second number: "))
    even_numbers = calculate_range_even(first_num,second_num)
    len_even_numbers = len(even_numbers)
    print(f"All the even numbers between {first_num} and {second_num} are {even_numbers} ;)")
    print(f"There are {len_even_numbers} of this in total :)")
except ValueError:
    print("Invalid, please try again and enter only integers :(")
