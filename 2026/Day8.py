from pathlib import Path

def day8(path: Path="input/day8.txt"):
    """
    Day 8 - https://adventofcode.com/2026/day/8
    Build String.
    Part 1: Read Substring at specific position
    Part 2: Read Substring at start + 100000000000000
    """

    with open(path) as f:
        data = f.read().splitlines()

    seed = data[0].removeprefix("Seed:").strip()
    start = int(''.join(filter(str.isnumeric, data[1])))
    length = int(''.join(filter(str.isnumeric, data[2])))

    extended = seed
    index = 0
    while len(extended) < start + length:
        new_string = extended[index:index*2+1]
        new_string = new_string[::-1] # reverse, [index*2:index-1:-1] also possible, just check index=0
        extended += new_string
        index += 1
    print(f"Password Task 1: {extended[start-1:start+length-1]}")

    """
    Part 2:
    Every round string grows by n, 
    Optimize time using -> search < or == total_length = seed + (n*(n+1))/2 for step n
    -> (search - seed)*2 <= n * (n+1)

    len = 25, step = 6, search = 20 -> len - search + step -> 11
    len = 25, step = 6, search = 24 -> len - search + step -> 7
    len = 19, step = 5, search = 17 -> len - search + step -> 7
    len = 14, step = 4, search = 11 -> len - search + step -> 7
    len = 7,  step = 2, search = 7  -> len - search + step -> 2

    1234 5 67 89 11      17 20   24
    abcd|1|22|333|4444|55555|666666|
         ^  ^     ^      ^   ^   ^  
         1  2     7      7   11  7
    -> 11 copied from 7, 17 copied from 7
    5 copied from 1, 6 copied from 3, 7 copied from 2
    """
    def find_iteration(search, len_seed):
        total_len = len_seed
        step = 0
        while total_len < search:
            step += 1
            total_len += step
        
        new_search = total_len - search + step
        return new_search

    start = start + 100000000000000
    pos_password = range(start-1, start+length-1)
    password = ""
    for search in pos_password:
        search += 1
        while search > len(seed):
            search = find_iteration(search, len(seed))
        password += seed[search-1]

    print(f"Password Task 2: {password}")
        
if __name__=="__main__":
    day8()