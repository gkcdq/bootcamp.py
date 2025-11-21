import sys
import string

def operation(A, B):
    zero = 0
    if (B) == 0:
        zero = 1
    Sum = A + B
    Dif = A - B
    Pro = A * B
    if zero == 0:
        Quo = A / B
        Rem = A % B
    print(f"Sum: {Sum}")
    print(f"Difference: {Dif}")
    print(f"Product: {Pro}")
    if zero == 0:
        print(f"Quotient: {Quo}")
        print(f"Remainder: {Rem}")
    else:
        print("Quotient: ERROR (division by 0)")
        print("Remainder: ERROR (division by 0)")
    
if __name__ == "__main__":
    if len(sys.argv) == 3:
        operation(int(sys.argv[1]), (int(sys.argv[2])))
    else:
        print("Usage: python operation.py <number1> <number2>")
        print("Example:")
        print("\tpython operation.py 10 3")