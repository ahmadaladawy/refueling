def main():
    while True:
        try:
            fraction = input("Fraction: ")
            percentage = convert(fraction)
        except (ValueError, ZeroDivisionError):
            continue
        print(gauge(percentage))
        break


def convert(fraction):
    try:
        numerator, denominator = fraction.split("/")
        x = int(numerator)
        y = int(denominator)
    except (AttributeError, ValueError):
        raise ValueError("fraction must be X/Y with integers")

    if y == 0:
        raise ZeroDivisionError("denominator cannot be zero")
    if x < 0 or y < 0 or x > y:
        raise ValueError("fraction must be between 0 and 1")

    return round(x / y * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


if __name__ == "__main__":
    main()
