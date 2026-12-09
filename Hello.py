n = int(input("Enter the cost: "))
sum = 0

sum += n // 100
c1 = n % 100
sum += c1 // 50
c2 = c1 % 50
sum += c2 // 20
c3 = c2 % 20       # Fixed: use c2 instead of n
sum += c3 // 10
c4 = c3 % 10
sum += c4 // 5
c5 = c4 % 5        # Fixed: use c4 instead of n
sum += c5 // 2
c6 = c5 % 2
sum += c6 // 1

print("Minimum number of notes =", sum)
