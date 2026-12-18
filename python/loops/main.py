# range() function

print("Numbers divisible by 4 between 30-80:")
for i in range(30, 81):
  if i % 4 == 0:
    print(i)

print()  

print("First 8 odd numbers from 15:")
for i in range(15, 30):
  if i % 2 == 1:
    print(i)

print()  

print("Counting backwards, divisible by 5:")
for i in range(50, 11, -1):
  if i % 5 == 0:
    print(i)

print()

print("Product of numbers divisible by 3 (1-30):")
for i in range(3, 31, 3):
  print(i)







