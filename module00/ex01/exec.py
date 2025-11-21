import sys

def exec_string_manipulation():
    if len(sys.argv) == 1:
        return
    av = sys.argv[1:]
    input = " ".join(av)
    swap_input = input.swapcase()
    reverse_input = swap_input[::-1]
    print(reverse_input)
    
if __name__ == "__main__":
    exec_string_manipulation()
    