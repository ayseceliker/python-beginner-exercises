number = int(input("Enter a three-digit number: "))

hundreds = number // 100
tens = (number // 10) % 10
ones = number % 10

print("Hundreds digit:", hundreds)
print("Tens digit:", tens)
print("Ones digit:", ones)
