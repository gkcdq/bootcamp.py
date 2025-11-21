kata = "The right format"
TARGET_LEN = 41
sep = '-' *TARGET_LEN
f_line = f"{kata:->{TARGET_LEN}}"
print(f_line)