from sys import argv
import locale

locale.setlocale(locale.LC_ALL, "en_US")

def costs_of_lines(paths, cost3):
    for line in paths:
        # Sinkhole value in the paths
        sinkhole = 0
        # Check if the row contains a sinkhole
        if 0 in line:
            indices = []
            # Find all sinkhole indices in the row
            for i, sinkhole_2 in enumerate(line):
                if sinkhole_2 == sinkhole:
                    indices.append(i)
                    # Adjust costs around each sinkhole in the row
                    for place in indices:
                        # Sinkhole is in the middle
                        if 0 < place < len(line) - 1:
                            right_side_of_lines(line, place, cost3)
                            left_side_of_lines(line, place, cost3)
                        # Sinkhole is at the beginning of the row
                        elif place == 0:
                            right_side_of_lines(line, place, cost3)
                        # Sinkhole is at the end of the row
                        elif place == len(line) - 1:
                            left_side_of_lines(line, place, cost3)

def right_side_of_lines(line, place, cost3):
    # Skip adjustment if the cell is also a sinkhole
    if line[place + 1] == 0:
        pass
    #  Adjusts the cost of the cell immediately to the right of a sinkhole
    else:
        line[place + 1] = cost3

def left_side_of_lines(line, place, cost3):
    # Skip adjustment if the cell is also a sinkhole
    if line[place - 1] == 0:
        pass
    #  Adjusts the cost of the cell immediately to the left of a sinkhole
    else:
        line[place - 1] = cost3


def costs_of_rows(paths, cost3):
    for line in paths:
        # Sinkhole value in the paths
        sinkhole = 0
        # Check if the row contains a sinkhole
        if 0 in line:
            indices = []
            # Find all sinkhole indices in the row
            for i, sinkhole_2 in enumerate(line):

                if sinkhole_2 == sinkhole:
                    indices.append(i)

            # Adjust costs based on the row's position in the paths

            # First row (only has a lower row)
            if line == paths[0]:
                for place in indices:
                    lower_row = paths[1]
                    down_side_of_rows(place, lower_row, cost3)
            # Last row (only has an upper row)
            elif line == paths[len(paths) - 1]:
                for place in indices:
                    upper_row = paths[len(paths) - 2]
                    up_side_of_rows(place, upper_row, cost3)
            # Middle rows (has both an upper and lower row)
            else:
                for place in indices:
                    upper_row = paths[paths.index(line) - 1]
                    lower_row =paths[paths.index(line) + 1]

                    up_side_of_rows(place, upper_row, cost3)
                    down_side_of_rows(place, lower_row, cost3)

def up_side_of_rows(place, upper_row, cost3):
    # Skip adjustment if the cell is also a sinkhole
    if upper_row[place] == 0:
        pass
    # Adjusts the cost of the cell directly above a sinkhole
    else:
        upper_row[place] = cost3

def down_side_of_rows(place, lower_row, cost3):
    # Skip adjustment if the cell is also a sinkhole
    if lower_row[place] == 0:
        pass
    # Adjusts the cost of the cell directly below a sinkhole
    else:
        lower_row[place] = cost3


def costs_of_crosses(paths, cost2, cost3):
    for line in paths:
        # Sinkhole value in the paths
        sinkhole = 0
        # Check if the row contains a sinkhole
        if 0 in line:
            indices = []
            # Find all sinkhole indices in the row
            for i, sinkhole_2 in enumerate(line):

                if sinkhole_2 == sinkhole:
                    indices.append(i)

            # Adjust costs based on the row's position in the grid

            # First row (only has a lower row for diagonal adjustment)
            if line == paths[0]:
                for place in indices:
                    lower_row = paths[1]
                    # Sinkhole in the first column
                    if place == 0:
                        right_side_of_crosses(place, lower_row, cost2, cost3)
                    # Sinkhole in the last column
                    elif place == len(line) - 1:
                        left_side_of_crosses(place, lower_row, cost2, cost3)
                    # Sinkhole in the middle of the row
                    else:
                        right_side_of_crosses(place, lower_row, cost2, cost3)
                        left_side_of_crosses(place, lower_row, cost2, cost3)
            # Last row (only has an upper row for diagonal adjustment)
            elif line == paths[len(paths) - 1]:
                for place in indices:
                    upper_row = paths[len(paths) - 2]
                    # Sinkhole in the first column
                    if place == 0:
                        right_side_of_crosses(place, upper_row, cost2, cost3)
                    # Sinkhole in the last column
                    elif place == len(line) - 1:
                        left_side_of_crosses(place, upper_row, cost2, cost3)
                    # Sinkhole in the middle of the row
                    else:
                        right_side_of_crosses(place, upper_row, cost2, cost3)
                        left_side_of_crosses(place, upper_row, cost2, cost3)
            # Middle rows (has both an upper and lower row for diagonal adjustment)
            else:
                for place in indices:
                    lower_row = paths[paths.index(line) + 1]
                    upper_row = paths[paths.index(line) - 1]
                    # Sinkhole in the first column
                    if place == 0:
                        right_side_of_crosses(place, lower_row, cost2, cost3)
                        right_side_of_crosses(place, upper_row, cost2, cost3)
                    # Sinkhole in the last column
                    elif place == len(line) - 1:
                        left_side_of_crosses(place, lower_row, cost2, cost3)
                        left_side_of_crosses(place, upper_row, cost2, cost3)
                    # Sinkhole in the middle of the row
                    else:
                        right_side_of_crosses(place, lower_row, cost2, cost3)
                        left_side_of_crosses(place, lower_row, cost2, cost3)
                        right_side_of_crosses(place, upper_row, cost2, cost3)
                        left_side_of_crosses(place, upper_row, cost2, cost3)

def right_side_of_crosses(place, row, cost2, cost3):
    # Skip if already a sinkhole or cost3
    if row[place + 1] == 0 or row[place + 1] == cost3:
        pass
    # Adjusts the diagonal/orthogonal cost to the right of a sinkhole
    else:
        row[place + 1] = cost2

def left_side_of_crosses(place, row, cost2, cost3):
    # Skip if already a sinkhole or cost3
    if row[place - 1] == 0 or row[place - 1] == cost3:
        pass
    # Adjusts the diagonal/orthogonal cost to the left of a sinkhole
    else:
        row[place - 1] = cost2


def find_route(paths, x, y, used, cost, path, min_cost, result_path):
    # Base case: If we reach the last column, update the minimum cost and the result path
    if y == len(paths[0]) - 1:
        if cost < min_cost[0]:
            min_cost[0] = cost     # Update the minimum cost
            result_path.clear()    # Clear the previous best path
            result_path.extend(path[:])     # Store the current path as the best path
        return
    # Define possible directions for movement (right, up, down, left)
    directions = [(0, 1), (-1, 0), (1, 0), (0, -1)]
    # Compute the coordinates of the next cell to explore
    for direction_of_x, direction_of_y in directions:
      next_step_of_x, next_step_of_y = x + direction_of_x, y + direction_of_y
      # Check if the next cell is valid and not yet used
      if was_road_used(paths, used, next_step_of_x, next_step_of_y):
          move_cost = paths[next_step_of_x][next_step_of_y]     # Get the movement cost of the next cell
          # Skip paths that already exceed the current minimum cost
          if cost + move_cost >= min_cost[0]:
              continue
          # Mark the cell as used and add it to the path
          used[next_step_of_x][next_step_of_y] = True
          path.append((next_step_of_x, next_step_of_y))
          # Recur to explore further
          find_route(paths, next_step_of_x, next_step_of_y, used, cost + move_cost, path, min_cost, result_path)
          # Backtrack: Unmark the cell and remove it from the path
          path.pop()
          used[next_step_of_x][next_step_of_y] = False


def was_road_used(paths, used, x, y):
    # Checks if a road can be used based on conditions
    return 0 <= x <= len(paths) - 1 and 0 <= y <= len(paths[0]) - 1 and paths[x][y] != 0 and not used[x][y]


def main(input_file, output_file):
    with open(input_file, 'r') as f:
        cost1, cost2, cost3 = map(int, f.readline().split())     # Read movement costs
        paths = [list(map(int, line.split())) for line in f]     # Read the paths into a 2D list
    # Clone the grid to keep the original for output purposes
    with open(input_file, 'r') as f:
        cost1, cost2, cost3 = map(int, f.readline().split())
        paths2 = [list(map(int, line.split())) for line in f]
    # Adjust costs around sinkholes
    costs_of_lines(paths, cost3)
    costs_of_rows(paths, cost3)
    costs_of_crosses(paths, cost2, cost3)
    # Initialize variables for finding the cheapest route
    rows, cols = len(paths), len(paths[0])
    used = [[False] * cols for _ in range(rows)]     # 2D array to track visited cells
    min_cost = [float('inf')]                        # Minimum cost found (start with infinity)
    result_path = []                                 # Store the coordinates of the cheapest path
    # Explore all possible paths starting from the leftmost column
    for row in range(rows):
        if paths[row][0] != 0:     # Only start from cells that are not sinkholes
            used[row][0] = True    # Mark the starting cell as used
            cost = paths[row][0]   # Initial cost is the value of the starting cell
            find_route(paths, row, 0, used, cost, [(row, 0)], min_cost, result_path)
            used[row][0] = False   # Unmark the starting cell after exploration
    # Prepare the output grid with the path marked
    output_map = [row[:] for row in paths2]     # Start with the original grid
    for x, y in result_path:                    # Mark the cells in the result path with 'X'
        output_map[x][y] = 'X'

    with open(output_file, 'w') as f:
        if min_cost[0] == float('inf'):
            f.write("There is no possible route!\n")
        else:
            f.write(f"Cost of the route: {min_cost[0]}\n")
            for row in output_map:
                f.write(" ".join(map(str, row)) + "\n")

    with open(output_file, "r") as f:
        lines = f.readlines()

    lines[-1] = lines[-1][:-1]     # Remove the trailing newline from the last line

    with open(output_file, 'w') as f:
        f.writelines(lines)

input_file = argv[1]
output_file = argv[2]

if __name__ == "__main__":
    main(input_file, output_file)