def is_adult(age):
    return "成年人" if age >= 18 else "未成年人"

def odd_or_even(n):
    return "偶數" if n % 2 == 0 else "奇數"

if __name__ == "__main__":
    age = 20
    print(age, "->", is_adult(age))
    for n in range(5):
        print(n, "是", odd_or_even(n))