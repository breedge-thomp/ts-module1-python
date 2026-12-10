while True:
    try:
        fraction = input("Fraction: ")

        numerator, denominator = fraction.split("/")

        numerator = int(numerator)
        denominator = int(denominator)

        percentage = (numerator / denominator) * 100

        if percentage <= 1:
            print("E")
        elif percentage >= 99:
            print("F")
        else:
            print(f"{percentage:.0f}%")

        break

    except ValueError:
        pass

    except ZeroDivisionError:
        pass



