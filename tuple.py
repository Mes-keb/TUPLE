# 10. Tuple Slicing
# Slicing means selecting a part of a tuple.
# The syntax is:
# tuple_name[start:end]
# The start position is included, but the end position is not included.
# example:
numbers = (10, 20, 30, 40, 50)
print(numbers[1:4])

# other examples:
numbers = (10, 20, 30, 40, 50)
print(numbers[:3])
print(numbers[2:])
print(numbers[:])

# 11. Slicing with steps
# A step tells python how many positions to skip
numbers = (1, 2, 3, 4, 5, 6, 7, 8)
print(numbers[::2])

# another example:
print(numbers[::3])

# 12. reverse a tuple
# we can use slicing to reverse a tuple.
animals = ("cat", "dog", "rabbit", "lion")
print(animals[::-1])

# part 3: tuple functions and methods
# 13. finding the number of items with len()
# the len() function counts the items.
animals = ("cat", "dog", "lion", "elephant")
print(len(animals))

# 14. checking if an item exists with in
# The in keyboard checks wether an item exists.
fruits = ("apple", "bannana", "orange")
print("apple" in fruits)
print("mango" in fruits)

# 15. checking if an item does not exist with not in
fruits = ("apple", "bannana", "orange")
print("mango" not in fruits)

# 16. counting items with count()
# the count() method tells us how many times an item appears.
numbers = (10, 20, 10, 30, 10, 40)
print(numbers.count(10))

# 17. finding an items position with index()
# the index() method finds the position of an item.
animals = ("cat", "dog", "lion", "rabbit")
print(animals.index("lion"))
# important: if an item appears more than once, index() returns its first position.
numbers = (5, 10, 5, 20)
print(numbers.index(5))

# 18. finding the smallest and largest numbers
# use min() and max().
numbers = (15, 5, 30, 10, 20)
print(min(numbers))
print(max(numbers))