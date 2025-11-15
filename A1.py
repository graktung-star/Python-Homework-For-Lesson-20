start = int(input("\nEnter the start of the range: "))
end = int(input("\nEnter the end of the range: "))

squares = [n**2 for n in range(start, end + 1)]

even_squares = [x for x in squares if x % 2 == 0]
odd_squares = [x for x in squares if x % 2 != 0]

print("\nAll square values:", squares)
print("\nEven square values:", even_squares)
print("\nOdd square values:", odd_squares,  "\n")