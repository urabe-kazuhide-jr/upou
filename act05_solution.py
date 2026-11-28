# ACT-05 Problem Set: act05_solution.py
# CMSC 202 Principles of Programming, A.Y. 2026-2027
#
# WHAT THIS PROGRAM DOES
#   It reads 2 inputs (your student number and a target overhang in cm),
#   computes your personal values, and finds the Leaning Tower of Lire
#   results from ACT-04 again, but this time with RECURSIVE FUNCTIONS
#   instead of loops. It prints 10 labeled lines. The first 8 must be the
#   same as your ACT-04 Problem Set for the same inputs.
#
# RULES
#   You MAY use: def, return, parameters, recursion (a function that calls
#   itself), if / elif / else, comparison operators (==, !=, <, <=, >, >=),
#   logical operators (and, or, not), arithmetic, assignment, and the
#   built-ins input(), int(), float(), round(), print().
#   Do NOT use: while or for ANYWHERE in this file (the repetition must come
#   from recursion), class, lambda, lists, tuples used as values, sets,
#   dictionaries, comprehensions, "x if c else y" one-line conditionals,
#   the word "in" to test membership, global, try / except / raise,
#   import (no math or sys module), or any other built-in such as sum(),
#   min(), max(), abs(), len().
#
# HOW TO COMPLETE THIS FILE
#   1. Do not change the function names or their parameters, the two
#      input() lines, or the line that computes t.
#   2. Find every line marked "# TODO" and replace the 0 (or the comment)
#      with the correct expression, base case, or recursive case from the
#      handout (Stage 4). Keep the variable names exactly as they are.
#   3. Each of the three functions must call ITSELF (that is what makes it
#      recursive). The autograder checks this.
#   4. Do not change the 10 print() lines at the bottom. They are checked
#      automatically, so the labels must stay exactly as written.
#   5. Test with the check key from the handout. Type these 2 inputs,
#      one per line:
#          2026-12345
#          20
#      Your last line should be:  STATUS: REACHED
#
#   This file already runs without errors (it prints zeros and
#   INVALID_TARGET), so you can run it after each change.
#   If you see "RecursionError: maximum recursion depth exceeded", one of
#   your functions never reaches a base case: check that every recursive
#   call moves closer to a base case.


# ---------------------------------------------------------------------
# FUNCTIONS (complete the TODOs; keep the names and parameters)
# ---------------------------------------------------------------------
def overhang(n, L):
    """Return the overhang (cm) of n blocks of length L.
    Block k adds L / (2 * k). With 0 blocks the overhang is 0."""
    # DONE base case: what is the overhang of 0 blocks?
    if n == 0:
        return 0.0
    # DONE recursive case: the overhang of the first n - 1 blocks
    #      plus what block n adds
    else:
        return overhang(n - 1, L) + L / (2 * n)




def count_needed(target, L, n):
    """Return the smallest number of blocks k, with k >= n, whose overhang
    is at least target. There is NO stock limit here.
    The main program calls it with n = 0."""
    # DONE base case: n blocks are already enough
    if overhang(n, L) >= target:
        return n
    # DONE recursive case: try one more block
    else:
        return count_needed(target, L, n + 1)


def count_used(target, L, stock, n):
    """Return how many blocks are stacked when the constrained simulation
    stops, starting from n blocks: stop when the overhang is at least
    target OR n has reached stock. The main program calls it with n = 0."""
    # DONE base case 1: target reached
    if overhang(n, L) >= target:
        return n
    # DONE base case 2: no blocks left
    elif n >= stock:
        return n
    # DONE recursive case: stack one more block
    else:
        return count_used(target, L, stock, n + 1)


# ---------------------------------------------------------------------
# INPUTS (given - do not change)
# input() has NO prompt text on purpose. A prompt such as "Enter target: "
# would be printed into the output, and the autograder reads that output.
# Friendly prompts belong in your ACT05_tower_recursive.py, not here.
# target is always a number, but it may be zero, negative, or too large.
# ---------------------------------------------------------------------
student_number = input()        # text, for example 2026-12345
target = float(input())         # the overhang you want, in cm (may have decimals)

# ---------------------------------------------------------------------
# P1 - Your personal values (same as ACT-04)
# ---------------------------------------------------------------------
# Given: this takes the last 4 characters of the student number and turns
# them into a whole number. Example: "2026-12345" gives t = 2345.
t = int(student_number[-4:])

L = 10 + t % 11              # DONE: replace 0 with the formula for L (block length in cm)
stock = 10 + t % 21           # DONE: replace 0 with the formula for stock (blocks available)

# ---------------------------------------------------------------------
# P2 - Input check (one True/False expression, no "if" here)
# ---------------------------------------------------------------------
input_ok = target >= 0 and target <= 3 * L       # DONE: replace 0: target is at least 0 AND at most 3 * L

# ---------------------------------------------------------------------
# P3 and P4 - Recursive search and depth
# These variables already hold the answer for an INVALID target.
# Change them only inside the "if input_ok:" block.
# ---------------------------------------------------------------------
blocks_needed = 0
blocks_used = 0
overhang_cm = 0.0
depth_needed = 0
depth_used = 0
status = "INVALID_TARGET"

if input_ok:
    status = "INVALID_TARGET"
    blocks_needed = count_needed(target, L, 0)
    blocks_used = count_used(target, L, stock, 0)
    overhang_cm = overhang(blocks_used, L)
    depth_needed = blocks_needed + 1  # depth is number of calls, which is blocks + 1
    depth_used = blocks_used + 1  # same logic for depth_used
    
    # DONE: set status to "REACHED" or "OUT_OF_BLOCKS" (see the handout).
    if overhang_cm >= target:
        status = "REACHED"
    else:
        status = "OUT_OF_BLOCKS"

# ---------------------------------------------------------------------
# OUTPUT (given - do not change these 10 lines)
# ---------------------------------------------------------------------
print("t:", t)
print("L:", L)
print("stock:", stock)
print("input_ok:", input_ok)
print("blocks_needed:", blocks_needed)
print("blocks_used:", blocks_used)
print("overhang:", round(overhang_cm, 4))
print("depth_needed:", depth_needed)
print("depth_used:", depth_used)
print("STATUS:", status)