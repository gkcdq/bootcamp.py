import sys
import string

def text_analyzer(text=None):
    if text is None:
        text = input("What text would you like to analyse? Please enter a string: ")
        
    if not isinstance(text, str):
        print("Erro: The argument provided is not a string")
        return
    upper = 0
    lower = 0
    punct = 0
    space = 0
    for char in text:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char.isspace:
            space += 1
        if char in string.punctuation:
            punct += 1
    print(f"The text contains {len(text)} printable character(s):")
    print(f"- {upper} upper letter(s)")
    print(f"- {lower} lower letter(s)")
    print(f"- {punct} punctuation mark(s)")
    print(f"- {space} space(s)")
    
if __name__ == "__main__":
    if len(sys.argv) == 2:
        text_analyzer(sys.argv[1])
    else:
        text_analyzer()