# CMSC 202 ACT-08 (BONUS): From-Scratch Search & Sort Lab + Problem Set
# act08_solution.py - Problem Set skeleton
#
# Student number: 2026-31080   Name: Kazuhide Jr. Urabe
#
# Complete every part marked TODO. Do not rename the functions or change
# their parameters. Do not change the GIVEN parts or the 15 print lines.
# Write every search and sort YOURSELF with loops. Not allowed: sorted(),
# .sort(), .index(), .find(), .count(), the "in" operator for searching
# (for example "if x in items"; a "for x in items" loop is fine), min(),
# max(), sum(), import, lambda, comprehensions, one-line conditionals
# (x if c else y), sets, global, try/except.

# ---------------------------------------------------------------------
# GIVEN FUNCTION (copy exactly; do not change)
# ---------------------------------------------------------------------
def make_prices(t):
    """GIVEN. Returns your list of 8 prices (in pesos) for the number t."""
    k = t % 96 + 1
    prices = []
    for i in range(7):
        prices.append((k * (i + 3)) % 97)
    prices.append(prices[2])
    return prices


# ---------------------------------------------------------------------
# THE FIVE REQUIRED FUNCTIONS (keep these names and parameters)
# ---------------------------------------------------------------------
def is_sorted(items):
    """Return True if every item is less than or equal to the item after
    it, and False otherwise. An empty list and a one-item list are sorted.
    Example: is_sorted([1, 3, 3, 9]) returns True; is_sorted([9, 1])
    returns False."""
    # Done
    """compare the current index to the next one, return False when current index is greater"""
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            return False
    return True


def linear_search(items, target):
    """Look at the items from left to right. Return the tuple
    (index, looks): the index of the FIRST item equal to target (or -1 if
    there is none), and how many items you looked at.
    Example: linear_search([4, 8, 1, 8], 8) returns (1, 2);
             linear_search([4, 8, 1, 6], 7) returns (-1, 4)."""

    looks = 0
    index = 0

    still_searching = True

    while still_searching and index < len(items):
        looks += 1
        if items[index] == target:
            still_searching = False
        index += 1
    if still_searching:
        return (-1, looks)
    return (index - 1, looks)


def find_all(items, target):
    """Return the list of ALL the indexes where target appears, from left
    to right, or [] if it is not there.
    Example: find_all([2, 9, 2, 2], 2) returns [0, 2, 3]."""
    # TODO
    index_found = []
    for index in range(len(items)):
        if items[index] == target:
            index_found.append(index)

    return index_found

def selection_sort(items):
    """Do NOT change items. Make a copy (for example with list(items)) and
    sort the copy from smallest to largest with selection sort:
      for each position i from 0 to len - 2:
          find the position of the smallest item from i to the end
          (if there is a tie, keep the FIRST one you found);
          if that position is not i, swap the two items and add 1 to swaps.
    Return the tuple (sorted_copy, swaps).
    Example: selection_sort([5, 4, 3, 2, 1]) returns ([1, 2, 3, 4, 5], 2)."""
    # TODO
    sorted_copy = items[:]
    swaps = 0
    for i in range(len(sorted_copy) - 1):
        temp_lowest = sorted_copy[i]
        temp_index = i
        for j in range(i+1, len(sorted_copy)):
            if temp_lowest > sorted_copy[j]:
                temp_lowest = sorted_copy[j]
                temp_index = j
        if temp_index != i:
            sorted_copy[temp_index] = sorted_copy[i]
            sorted_copy[i] = temp_lowest
            swaps += 1
    return sorted_copy, swaps

def binary_search(items, target):
    """items must be SORTED from smallest to largest. Use low = 0 and
    high = len(items) - 1. While low <= high: mid = (low + high) // 2, add
    1 to looks, and compare items[mid] with target: equal -> return
    (mid, looks); smaller -> low = mid + 1; bigger -> high = mid - 1.
    If the loop ends, return (-1, looks).
    Example: binary_search([1, 3, 5, 7, 9, 11, 13], 13) returns (6, 3)."""
    looks = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        looks += 1
        if items[mid] == target:
            return (mid, looks)
        elif items[mid] < target:
            low = mid +1
        elif items[mid] > target:
            high = mid -1

    return (-1, looks)


# ---------------------------------------------------------------------
# INPUT (given - do not change)
# input() has NO prompt text on purpose: the autograder reads the output.
# ---------------------------------------------------------------------
student_number = input()        # text, for example 2026-12345
t = int(student_number[-4:])
prices = make_prices(t)
x_in = prices[(t // 10) % 7]     # a price that IS in your list
x_out = 97 - (t % 96 + 1)       # a price that is NOT in your list
big = list(range(1, 1001))      # 1, 2, 3, ..., 1000 (already sorted)
big_target = t % 1000 + 1

# ---------------------------------------------------------------------
# P1 - Search your unsorted list with linear search
# ---------------------------------------------------------------------
linear_in = linear_search(prices, x_in)     # TODO: call linear_search with prices and x_in
linear_out = linear_search(prices, x_out)    # TODO: call linear_search with prices and x_out
all_in = find_all(prices, x_in)             # TODO: call find_all with prices and x_in

# ---------------------------------------------------------------------
# P2 - Sort, then search the sorted list with binary search
# ---------------------------------------------------------------------
sorted_prices, swaps = selection_sort(prices)      # TODO: call selection_sort with prices; it returns
                                                # TODO: ... the sorted copy AND the number of swaps
sorted_check = (is_sorted(prices), is_sorted(sorted_prices))   # TODO: (is_sorted(prices), is_sorted(sorted_prices))
binary_in = binary_search(sorted_prices, x_in)     # TODO: call binary_search with sorted_prices and x_in
binary_out = binary_search(sorted_prices, x_out)     # TODO: call binary_search with sorted_prices and x_out

# ---------------------------------------------------------------------
# P3 - The big list: linear search vs binary search
# ---------------------------------------------------------------------
big_linear = linear_search(big, big_target)    # TODO: call linear_search with big and big_target
big_binary = binary_search(big, big_target)    # TODO: call binary_search with big and big_target
check = str(swaps) + "-" + str(linear_in[1]) + "-" + str(binary_in[1]) + "-" + str(binary_out[1]) + "-" + str(big_binary[1])              # TODO: swaps, then the looks of linear_in, binary_in,
                        #       binary_out, and big_binary, joined by "-"
                        #       (for example "6-4-2-3-10")

# ---------------------------------------------------------------------
# OUTPUT (given - do not change these 15 lines)
# ---------------------------------------------------------------------
print("t:", t)
print("prices:", prices)
print("x_in:", x_in)
print("x_out:", x_out)
print("linear_in:", linear_in)
print("linear_out:", linear_out)
print("all_in:", all_in)
print("sorted_prices:", sorted_prices)
print("swaps:", swaps)
print("sorted_check:", sorted_check)
print("binary_in:", binary_in)
print("binary_out:", binary_out)
print("big_linear:", big_linear)
print("big_binary:", big_binary)
print("CHECK:", check)

# ---------------------------------------------------------------------
# MY TESTS (Stage 3) - your own tests and the search-cost lab.
# Set RUN_MY_TESTS = True while you work. You may leave it True or False
# when you submit. Do not start these print lines with the labels above.
# ---------------------------------------------------------------------
RUN_MY_TESTS = True
if RUN_MY_TESTS:
    print("--- my tests ---")
    # TODO: your LA-08 test cases, for example:
    # print("test 1:", linear_search([], 5), "expected (-1, 0)")
    # TODO: the search-cost lab (Stage 3), for example:
    # n = 10
    # print("lab n =", n, linear_search(list(range(1, n + 1)), n + 1), binary_search(list(range(1, n + 1)), n + 1))
