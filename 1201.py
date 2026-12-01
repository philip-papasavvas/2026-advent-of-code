from collections import Counter
import math
import numpy as np
import os

if __name__ == '__main__':

    # read the file
    current_dir = os.path.abspath(os.getcwd())
    data_dir = os.path.join(current_dir, 'data')

    input_arr = np.loadtxt(os.path.join(data_dir, 'day1.txt'))

    # coerce into an array
    input_list = list(input_arr)

    # Part 1
    counter_with_frequency = Counter(input_list)
    top_three_counts = counter_with_frequency.most_common(n=3)
    print(f"Top 3 counts: {top_three_counts}")
    print(f"Top 3 numbers: {[item for item, cnt in top_three_counts]}")

    print(f"Multiplied together: {math.prod([item for item, cnt in top_three_counts])}")

    # Part 2
    bottom_three_counts_with_frequency = [counter_with_frequency.most_common()[-i] for i in range(1,4)]
    print(f"Multiplied together: {math.prod([item for item, cnt in bottom_three_counts_with_frequency])}")

    # two gold stars