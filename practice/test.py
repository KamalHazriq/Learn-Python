# a = [3, 5] < [3, 7]
a = [3, 5] < [3, 7]
# The result is True.

# b = [3, 5] < [3, 5, 6]
b = [3, 5] < [3, 5, 6]
# The result is True.

# c = [3, 5, 7] < [3, 7, 2]
c = [3, 5, 7] < [3, 7, 2]
# The result is False.

# d = [7, "three", 5] < [7, "two", 2]
d = [7, "three", 5] < [7, "two", 2]
# The result is False.

# Concatenate the results and print them
result = [a, b, c, d]
print(result)  # Output: [True, True, False, False]
