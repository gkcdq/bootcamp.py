import sys

def whois():
    if len(sys.argv) > 2:
        raise AssertionError("more than one argument is provided")
    if len(sys.argv) == 1:
        return
    try:
        number = int(sys.argv[1])
    except ValueError:
        raise AssertionError("argument is not an integer")
    if number == 0:
        print("I'm Zero")
    elif number % 2 == 0:
        print("I'm Even")
    else:
        print("I'm Odd")

if __name__ == "__main__":
    try:
        whois()
    except AssertionError as e:
        print(f"AssertionError: {e}")