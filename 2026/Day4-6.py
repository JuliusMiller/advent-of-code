from pathlib import Path

def day4(path: Path="input/day4.txt"):
    """
    Day 4 - https://adventofcode.com/2026/day/4
    Find smallest reapeating substring in string
    Part 1: Sum of the length of all substrings
    """

    with open(path) as f:
        data = [x for x in f.read().split()]    

    POSSIBLE_COLORS = "roygbv"

    def check_substring(barcode: str, substring: str):
        # Multiply substring and find correct length
        substring_mult = len(barcode) // len(substring) + 1
        substring_long = (substring * substring_mult)[:len(barcode)]

        for e_barcode, e_substring in zip(barcode, substring_long):
            if e_barcode == "?": 
                continue
            if e_barcode != e_substring:
                return False
        return True          

    def find_substring(barcode: str, substring: str, smallest_substring: int):
        search_colors = ""
        for color in POSSIBLE_COLORS: # Not every color is possible
            if barcode.find(color) != -1:
                search_colors += color
        if search_colors == "":
            search_colors = "r"
                
        for i, element in enumerate(barcode):
            if element == "?": # Wildcard                  
                for color in search_colors:
                    test_barcode = barcode[:i] + color + barcode[i+1:]
                    smallest_substring = find_substring(test_barcode,"", smallest_substring)
            else:
                substring += element
                if len(substring) >= smallest_substring:
                    break
                if check_substring(barcode, substring):
                    smallest_substring =  len(substring)
        # print(f"Substring found: {substring}, Length: {smallest_substring}")
        return smallest_substring

    total_sum = 0
    for barcode in data:
        substring = ""
        total_sum += find_substring(barcode, substring, smallest_substring=len(barcode))
    print(f"Total Sum: {total_sum}")


def day4_2(path: Path="input/day4.txt"):
    """
    Day 4 - https://adventofcode.com/2026/day/4
    Find smallest reapeating substring in string
    Part 2: One String, find smallest substring
    """
    
    with open(path) as f:
        data = f.read().replace("\n", "")

    barcode = data
    result = 0
    # Slice list in periodic steps and save characters in set
    # If set contains more than one character the period is wrong -> Increase Step size, increases period
    # If all possible starting points are passing, this is the smallest period.
    for i in range(1, len(data) + 1):
        if all(len(set(barcode[j::i]) - {"?"}) <= 1 for j in range(i)):
            result = i
            break
    print(f"Length: {result}")


if __name__=="__main__":
    # day4()
    day4_2()
