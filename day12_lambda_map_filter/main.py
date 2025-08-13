nums = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x*x, nums))
print("squared:", squared)

evens = list(filter(lambda x: x % 2 == 0, nums))
print("evens:", evens)

a = [1, 2, 3]
b = ["a", "b", "c"]
z = list(zip(a, b))
print("zip:", z)