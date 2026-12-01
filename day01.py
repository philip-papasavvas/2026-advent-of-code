from collections import Counter
import math
import numpy as np
import os

if __name__ == '__main__':

    # read the file
    current_dir = os.path.abspath(os.getcwd())
    # data_dir = os.path.join(current_dir, 'data')
    # input_arr = np.loadtxt(os.path.join(data_dir, 'day1.txt'))
    # coerce into an array
    # input_list = list(input_arr)

    # use pathlib instead
    from pathlib import Path
    input_list = [int(x) for x in Path('data/day1.txt').read_text().split()]


    # Part 1
    counter_with_frequency = Counter(input_list)
    top_three_counts = counter_with_frequency.most_common(n=3)
    print(f"Top 3 counts: {top_three_counts}")
    print(f"Top 3 numbers: {[item for item, cnt in top_three_counts]}")

    print(f"Multiplied together: {math.prod([item for item, cnt in top_three_counts]):.0f}")

    # Part 2
    most_common = counter_with_frequency.most_common()
    bottom_three_counts = [x for x, v in most_common[-3::]]
    print(f"Multiplied together: {math.prod(bottom_three_counts):.0f}")

