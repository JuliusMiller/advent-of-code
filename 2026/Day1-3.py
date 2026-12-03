from pathlib import Path

def day1(path: Path="input/day1.txt"):
    """
    Day 1 - https://adventofcode.com/2026/day/1
    Count how often each ID appears.
    Part 1: product of the 3 most common IDs.
    Part 2: product of the 3 least common IDs.
    """
    with open(path) as f:
        ids = [int(x) for x in f.read().split()]

    ids_counted = {}
    for i in ids:
        ids_counted[i] = ids_counted.get(i, 0) + 1

    ids_sorted = sorted(ids_counted.items(), key=lambda item: item[1], reverse=True)

    most_common = ids_sorted[0][0] * ids_sorted[1][0] * ids_sorted[2][0]
    least_common = ids_sorted[-1][0] * ids_sorted[-2][0] * ids_sorted[-3][0]
    print(f"Most common: {most_common}")
    print(f"Least common: {least_common}")

def day2(challenge2: bool = False, path: Path="input/day2.txt"):
    """
    Day 2 - https://adventofcode.com/2026/day/2
    A robot starts at red on a ring of colored waypoints (roygbv) and, for each
    color in its program, moves forward to the next waypoint of that color.
    Part 1: total distance travelled.
    Part 2: reorder the program to maximise the distance (sort by "rvbgyo",
            e.g. "rrvvbbggyyoo").
    """
    with open(path) as f:
        program = f.read()
    
    if challenge2:
        optimal_length = "rvbgyo"
        program = ''.join(sorted(program, key= lambda x: optimal_length.index(x)))


    waypoints = "roygbv"
    amount_waypoints = len(waypoints)
    current_pos = 1
    total_distance = 0

    for target in program:
        distance = 1 # Robot cant stand, always has to move
        for _ in range(amount_waypoints):
            if target == waypoints[current_pos]:
                total_distance += distance
                current_pos = (current_pos + 1) % amount_waypoints
                break
            else:
                distance += 1
                current_pos = (current_pos + 1) % amount_waypoints
    print(f"Total Distance: {total_distance}")
        
def day3(path: Path ="input/day3.txt"):
    """
    Day 3 part 1 - https://adventofcode.com/2026/day/3
    Grid of trees (#) and ground (.). Count grid-aligned squares with a tree
    on all four corners.
    """
    with open(path) as f:
        data = f.read()

    forest = list(data.strip().replace(" ", "").split("\n"))

    square_counter = 0

    forest_row_amount = len(forest)

    for i, row in enumerate(forest):
        for j, tree in enumerate(row):
            if (tree == "#"):
                tree_row_idx, tree_column_idx = (i, j)
                for next_tree in range(tree_column_idx + 1, len(row)):
                    if forest[tree_row_idx][next_tree] == "#": # Find next tree in row
                        steps = next_tree - tree_column_idx
                        if tree_row_idx + steps < forest_row_amount: # Check if still in forest
                            if forest[tree_row_idx + steps][tree_column_idx] == "#" and forest[tree_row_idx + steps][tree_column_idx + steps] == "#":
                                square_counter += 1


    print(f"Squares: {square_counter}")

def day3_2(path: Path="input/day3.txt"):
    """
    Day 3 part 2 - https://adventofcode.com/2026/day/3
    Same as part 1, but squares may be rotated at any angle.

    Worked examples (test/day3_part2_1.txt and _2.txt):
    """
    with open(path) as f:
        data = f.read()

    forest = list(data.strip().replace(" ", "").split("\n"))
    
    square_counter = 0
    
    forest_row_amount = len(forest)

    def x_y_dist(x:tuple, y:tuple):
        """
        Args:
            x (tuple): Coordinates first tree
            y (tuple): Coordinates second tree

        Returns:
            (int, int): Distance in row (x-Distance), Distance in column (y-Distance)
        """
        return (abs(y[1] - x[1]), y[0] - x[0])

    for tree_row_idx, row in enumerate(forest):
        for tree_column_idx, tree in enumerate(row):
            if (tree == "#"):
                # check min space to the end => Thats how many rows I need to check
                rotate_boundary = min(tree_column_idx, len(row) - 1 - tree_column_idx)
                for i in range(len(forest[tree_row_idx:tree_row_idx+rotate_boundary+1])):
                    current_row = tree_row_idx + i

                    if current_row == tree_row_idx:
                        interval = range(tree_column_idx + 1, len(row)) # Same row, just check upcoming trees
                    else:
                        interval = range(len(row))

                    for current_column in interval:
                        if forest[current_row][current_column] == "#": # Find next tree in row
                            x, y = x_y_dist((tree_row_idx, tree_column_idx), (current_row, current_column))

                            if (tree_row_idx + x < forest_row_amount and current_row + x < forest_row_amount and 
                                tree_column_idx + y >= 0 and current_column + y >= 0): # Check forest boundaries

                                if current_column > tree_column_idx:
                                    y *= -1
                                tree3 = forest[tree_row_idx + x][tree_column_idx + y] == "#"
                                tree4 = forest[current_row + x][current_column + y] == "#"
                                if tree3 and tree4:
                                    if tree_row_idx + x < current_row: # Square already counted
                                        continue
                                    if x - y == 0: # Square already counted, 45 Degree rotation
                                        continue
                                    square_counter += 1

    print(f"Squares: {square_counter}")

                

if __name__=="__main__":
    # day1()
    # day2(challenge2=True)
    day3_2()


