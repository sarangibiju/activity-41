digit = int(input("enter the number"))
count = 0
while digit > 0:
    digit = digit // 10
    count = count + 1
print("Number of digit is", count)