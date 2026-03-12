def romanToInt(s: str) -> int:
    roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev_value = 0
    
    for char in reversed(s):
        current_value = roman_map[char]
        
        if current_value < prev_value:
            total -= current_value
        else:
            total += current_value
            
        prev_value = current_value
        
    return total

# if else 

# MXVI s = IVXM, 1 < 5 = 1 + 5 = 6 16 1016 M current value = 1000'se total.



# IIXV VXII