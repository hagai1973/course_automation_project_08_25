
def analyze_string(s):
    last_char = s[-1]
    if s.count(last_char) > 1:
        return True
    else:
        return False

str = "this is a string for analysis"

print(f"is true? {analyze_string(str)}")