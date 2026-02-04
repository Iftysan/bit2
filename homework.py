def reverse_bits(n):
    result = 0
    while n > 0:
        result = (result << 1) | (n & 1)
        n >>= 1
    return result

number = int(input("Enter a number: "))
reversed_number = reverse_bits(number)
print("Reversed bits result:", reversed_number)
