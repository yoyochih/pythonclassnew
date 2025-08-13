def bmi(h_cm, w_kg):
    h_m = h_cm / 100
    val = w_kg / (h_m ** 2)
    return val

def category(b):
    if b < 18.5:
        return "過輕"
    elif b < 24:
        return "正常"
    elif b < 27:
        return "過重"
    else:
        return "肥胖"

if __name__ == "__main__":
    h = 175
    w = 70
    b = bmi(h, w)
    print(f"BMI={b:.2f}，分類={category(b)}")