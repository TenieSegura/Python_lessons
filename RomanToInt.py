
def romanToInt(s):
    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    n = len(s)
    roman_value_sum = 0
    for i in range(n):
        roman_value_sum += roman_values[s[i]]

    return roman_value_sum

      





print(romanToInt('X'))
