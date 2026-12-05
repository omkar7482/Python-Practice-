'''Check If a Number is a Decreasing 4-Digit Number
Write a function is_decreasing_number(n: int) -> bool that checks if a given 4-digit number is decreasing, meaning each digit is strictly less than the digit before it (from left to right).

The function should return True if the number meets the criteria and False otherwise.

Constraints

The input number will be a 4-digit number, which means it will be in the range of 1000 to 9999.
Example

>>> is_decreasing_number(4321)
True
>>> is_decreasing_number(4312)
False
>>> is_decreasing_number(9876)
True
>>> is_decreasing_number(1111)
False
>>> is_decreasing_number(3210)
True
Template Code(Click to Expand)
NOTE: You can use the below tools for working out and debugging. Click to open them in new tab.'''


def is_decreasing_number(n):
    a = []
    for i in n :
        a.append(i)

    if a[0] > a[1] > a[2] > a[3]:
        return True
    else:
        return False



a = str(input())
print(is_decreasing_number(a))
