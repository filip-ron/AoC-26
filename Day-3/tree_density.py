def read_grid(filename):
    with (open(filename)) as file:
        return file.read().splitlines()
    
def count_squares(grid):
    counter = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '#':
                for k in range(j + 1, len(grid[i])):
                    if grid[i][k] == '#':
                        d = k - j
                        if i + d >= len(grid):
                            break
                        if grid[i+d][j] == '#' and grid[i+d][k] == '#':
                            counter += 1

    return counter

def count_squares_rotation(grid):
    counter = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '#':
                for k in range(i, len(grid)):
                    for l in range(j+1, len(grid[k])):
                        if grid[k][l] == '#':
                            x = k - i
                            y = l - j
                            if i + x + y >= len(grid) or j-x < 0:
                                break
                            if grid[i+y][j-x] == '#' and grid[k+y][l-x] == '#':
                                counter += 1
    return counter

print(count_squares(read_grid("grid.txt")))
print(count_squares_rotation(read_grid("grid.txt")))
   
             

    