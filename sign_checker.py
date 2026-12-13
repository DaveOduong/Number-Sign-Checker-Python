def classify_sign(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    return "Zero"


if __name__ == "__main__":
    raw = input("Enter a number: ").strip()
    try:
        num = float(raw)
        print(classify_sign(num))
    except ValueError:
        print("Invalid number.")
