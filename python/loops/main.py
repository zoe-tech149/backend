num1 = int(input())
num2 = int(input())

for num in range(num1, num2):
  if num % 2 == 0 and num > 5:
    print(f"First even number greater than 5: {num}")
    break

for num in range(num1, num2):
  if num % 7 == 0:
    print(f"First number divisible by 7: {num}")
    break