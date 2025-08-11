def format_patent_number(number):
    # Add commas as thousands separators to the integer part
    result = ""
    count = 0
    for digit in reversed(str(number)):
        if count > 0 and count % 3 == 0:
            result = "," + result
        result = digit + result
        count += 1

    # Combine the integer and decimal parts with a period (.) separator
    return result


print(format_patent_number(112416897))
