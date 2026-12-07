from pathlib import Path

def day7(path: Path=Path(__file__).parent / "input/day7.txt"):
    """
    Day 7 - https://adventofcode.com/2026/day/7
    List with Coordinates and Instructions
    Part 1: Find SHOVEL
    Part 2: Find X
    """
    with open(path) as f:
        data = f.read().splitlines()

    point_list = {}

    def find_coords(target):
        if target in point_list:
            return point_list[target]
            
        target_line = []
        for line in data:
            index = line.find(target)
            if index == 0 and line[len(target)] == " ":
                target_line = line.split(" ")
                break

        if target_line[2] == "between":
            point1 = find_coords(target_line[3])
            point2 = find_coords(target_line[5])
            new_point = (point1[0] + point2[0]) // 2, (point1[1] + point2[1]) // 2
            point_list[target] = new_point
            return new_point

        if target_line[3] == "from":
            point1 = find_coords(target_line[4])
            coords = tuple([int(x) for x in target_line[2].split(",")])
            new_point = point1[0] + coords[0], point1[1] + coords[1]
            point_list[target] = new_point
            return new_point
        
        if target_line[2] == "at":
            new_point = tuple([int(x) for x in target_line[3].split(",")])
            point_list[target] = new_point
            return new_point
        return None
     
    print(f"Shovel at: {find_coords("SHOVEL")}")

def day7_2():
    # Part 2: Find X
    # Not solved yet :(
    return



if __name__=="__main__":
    day7()