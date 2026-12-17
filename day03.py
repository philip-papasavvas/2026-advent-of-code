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