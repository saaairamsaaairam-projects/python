
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("logical operators")
print(a > 0 and b > 0)
print(a > 0 or b > 0)
print(not (a > 0), end = '\n \n')


# bitwise

print("bitwise operators")
print("Bitwise AND (&):", a & b)
print("Bitwise OR (|):", a | b)
print("Bitwise XOR (^):", a ^ b)
print("Bitwise NOT (~a):", ~a)
print("Left Shift (a << 1):", a << 1)
print("Right Shift (a >> 1):", a >> 1, end = '\n \n')

#membership
print("membership operators")
print('sai' in 'sai satwik')
print('bhaswanth' in 'sai satwik', end = '\n \n')

#identity
print("identity operators")
s = "sai"
i = s
r = "Sai"
print(i is s)
print(r is not s)
