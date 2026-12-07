from pathlib import Path
from collections import deque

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


def day5(path: Path="input/day5.txt"):
    """
        Day 5 - https://adventofcode.com/2026/day/5
        Convert button presses into results
        Part 1: Max 3 Button presses, sum of all results
        Part 2: Infinite Button presses, result < 10000, sum of all results
        """

    with open(path) as f:
        buttons = f.read().replace("[", "").replace("]", "").split(" ")

    def interpret_button(microwave: str, button: str) -> str:
        result = ""
        if len(button) == 1:
            if microwave == "0":
                result = button
            else:
                result = microwave + button
        else:
            if button[1] == "-" and button[2] == ">":
                result = microwave.replace(button[0], button[3])
            if button[0] == "*":
                result = str(int(microwave) * int(button[1]))
            if button[0] == "/":
                result = str(int(microwave) // int(button[1]))
            if button == "bksp":
                if len(microwave) == 1:
                    result = "0"
                else:
                    result = microwave[:-1]
            if button == "oct":
                result = oct(int(microwave))[2:]
        return result

    start_buttons = []
    for button in buttons:
        if (len(button) == 1 or button.find("0->") != -1):
            start_buttons += [button]

    def task_1():
        microwave_set = set()
        for btn in start_buttons:
            microwave = "0"
            microwave = interpret_button(microwave, btn)
            for btn2 in buttons:
                temp_microwave = microwave
                microwave = interpret_button(microwave, btn2)
                for btn3 in buttons:
                    microwave_set.add(interpret_button(microwave, btn3))
                microwave = temp_microwave
        print(f"Task1: Total sum: {sum(int(x) for x in microwave_set)}")

    def task_2():
        # similar to bfs, apply all buttons if result has not been seen, otherwise stop.
        to_visit =  ["0"]  # Solve task 1 better by saving depth and stopping after 3
        seen = {"0"}
        while to_visit:
            result = to_visit.pop(0)
            for btn in buttons:
                new_result = interpret_button(result, btn)
                if len(new_result) < 5 and new_result not in seen: # result < 10000
                    to_visit.append(new_result)
                    seen.add(new_result)
            
        print(f"Task2: Total sum: {sum(int(x) for x in seen)}")

    task_1()
    task_2()


def day6(path: Path="input/day6.txt"):
    """
    Day 6 - https://adventofcode.com/2026/day/6
    Build up a grid with nodes and edges
    Part 1: Find node in middle
    Part 2: what are the coordinates of the light with ID 2026?
    """

    with open(path) as f:
        data = f.read().splitlines()

    # Build Grid: Add all Edges to the Nodes
    grid = {}
    for line in data:
        node, edges = line.split("-")
        edges = edges.split(",")
        if node not in grid:
            grid[node] = { x for x in edges }
        else:
            grid[node].update(edges)

        for edge in edges:
            if edge not in grid:
                grid[edge] = { node }
            else:
                grid[edge].add(node)

    def start_end_path(start, end, grid):
        # bfs
        seen =  { start }
        to_visit = [(0, start)]
        while to_visit:
            depth, node = to_visit.pop(0)
            if node == end:
                return depth
            for edge in grid[node]:
                if edge not in seen:
                    to_visit.append((depth + 1, edge))
                    seen.add(edge)
        return False # Never happens, except end is not in grid


    def task1():
        # Grid is a square: Find node that has the same distance to all 4 corners
        corners = []
        for key in grid:
            if len(grid[key]) == 2:
                corners.append(key)

        middle = 0
        for key in grid:
            distances = { start_end_path(key, corner, grid) for corner in corners }
            if len(distances) == 1:
                middle = key
                break
        print("Middle: ", middle)

    def task2():
        # 1 = (47,30), 2 = (29,59), 3 = (56,35)
        ids = [("1", (47,30)), ("2", (29,59)), ("3", (56,35))]

        def find_coords_of_light(light_list, target_light):
            all_coords = set()
            for id in light_list:
                dis_to_light = start_end_path(id[0], target_light, grid)
                points_in_distance = set()
                id_x, id_y = id[1]
                for x in range(dis_to_light + 1):
                    y = dis_to_light - x
                    new_coords =  { (id_x+x, id_y+y), (id_x+x,  id_y-y), (id_x-x,  id_y+y), (id_x-x, id_y-y) }
                    points_in_distance.update(new_coords)
                if len(all_coords) > 1:
                    all_coords &= points_in_distance
                else: # set is empty in first run
                    all_coords.update(points_in_distance)
            return all_coords # straight line with possibilities of target light

        done = find_coords_of_light(ids, target_light="2026")
        while len(done) > 1:
            counter = 1
            new_light = str(int(ids[-1][0]) + counter)
            anchor = find_coords_of_light(ids, target_light=new_light)
            while len(anchor) > 1:  # anchor not exact
                counter += 1
                new_light = str(int(ids[-1][0]) + counter)
                anchor = find_coords_of_light(ids, target_light=new_light)
            ids.append((new_light, (anchor.pop())))
            done = find_coords_of_light(ids, target_light="2026")
        print(f"Position 2026: {done}")

    task1()
    task2()

            

if __name__=="__main__":
    # day4()
    # day4_2()
    # day5()
    # day6("test/day6_1.txt")
    day6()