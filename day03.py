# ok so essentially we need to get the dimensions of arrays and keep slicing those
# arrays into different chunks, and assess whether or not there are # at the corners of
# each of the four squares to tell if there are trees

# here is one
# #...#
# .....
# .....
# .....
# #...#

# and another
# .#..#
# .....
# .....
# .#..#
# .....

# so essentially we want to traverse the input and then to separate out all of these into
# little squares

# in this case this is a 5x5 square, so maybe we can flatten it?
input_grid = """
 #...#
 .....
 .....
 .....
 #...#
"""

grid = input_grid.strip().split()

# row = r, c = column, k = number of cells to corner
# (r, c)        (r, c + k)
# (r + k, c)    (r + k, c + k)

r = 0
c = 0
k = 4

# now we need to write a function to check if the four cells are trees:
def is_square(grid, r, c, k) -> bool:
    # find the four corners
    top_left = grid[r][c]
    top_right = grid[r][c+k]
    bottom_left= grid[r+k][c]
    bottom_right = grid[r+k][c+k]
    corners = [top_left, top_right, bottom_left, bottom_right]
    return set(corners) == set('#')

print(is_square(grid, r=0, c=0, k=4))

new_input_grid = """
.#..#
.....
.....
.#..#
.....
"""

print(is_square(grid=new_input_grid.strip().split(), r=0, c=1, k=3))

# since the square is 5x5, last, row and column index is 4, so the max is r + k = 4,
# and c+k = 4

# so with k = 3, r can be 0, 1 and c can be 0, 1 (2 values each)
# and with k = 1, r can be 0,1,2,3 and same for c (4 values possible)
# so k + num values = 5, and 5 is the size of the grid (n), so n = 5

# number of values for r is n - k, and r in range(n-k)

n=5
k=1
r = [x for x in range(n-k)] # 0,1,2,3
c = [x for x in range(n-k)]

# smallest k in a grid is 1, and largest k for a grid with n=5, is 4.

input_grid = """
 #.#
 ...
 #.#
"""

def count_squares(grid_text) -> int:
    count = 0
    grid_text = grid_text.strip().split()
    n = len(grid_text)
    for k in range(1,n):
        for row in list(range(n-k)):
            for col in list(range(n-k)):
                # print(f"{row,col, k}")
                result = is_square(grid_text, row, col, k)
                result_count = 1 if result == True else 0
                count += result_count
    return count
