# ACT-04 Problem Set: act04_solution.py
# CMSC 202 Principles of Programming, A.Y. 2026-2027
#
# WHAT THIS PROGRAM DOES
#   It reads 2 inputs (your student number and a target overhang in cm),
#   computes your personal values, simulates stacking blocks of the Leaning
#   Tower of Lire ONE BLOCK AT A TIME with loops, and prints 8 labeled lines.
#
# RULES (the same rules as ACT04_tower.py)
#   You MAY use: while, for with range(), if / elif / else, comparison
#   operators (==, !=, <, <=, >, >=), logical operators (and, or, not),
#   arithmetic, assignment, and the built-ins input(), int(), float(),
#   round(), print(), range().
#   Do NOT use: def, class, lambda, lists, sets, dictionaries,
#   comprehensions, "x if c else y" one-line conditionals, the word "in" to
#   test membership (the "in" of "for k in range(...)" is fine),
#   try / except / raise, import (no math module), or any other built-in
#   such as sum(), min(), max(), abs(), len().
#
# HOW TO COMPLETE THIS FILE
#   1. Do not change the two input() lines or the line that computes t.
#   2. Find every line marked "# TODO" and replace the 0 (or the comment)
#      with the correct expression or loop from the handout (Stage 4).
#      Keep the variable names exactly as they are.
#   3. Do not change the 8 print() lines at the bottom. They are checked
#      automatically, so the labels must stay exactly as written.
#   4. Test with the check key from the handout. Type these 2 inputs,
#      one per line:
#          2026-12345
#          20
#      Your last line should be:  STATUS: REACHED
#
#   This file already runs without errors (it prints zeros and
#   INVALID_TARGET), so you can run it after each change and watch the
#   values appear. If your program seems to "hang" (prints nothing and never
#   stops), your while loop never becomes False: press Ctrl+C and check
#   what changes inside the loop.

# ---------------------------------------------------------------------
# INPUTS (given - do not change)
# input() has NO prompt text on purpose. A prompt such as "Enter target: "
# would be printed into the output, and the autograder reads that output.
# Friendly prompts belong in your ACT04_tower.py, not here.
# target is always a number, but it may be zero, negative, or too large.
# ---------------------------------------------------------------------
student_number = input()        # text, for example 2026-12345
target = float(input())         # the overhang you want, in cm (may have decimals)

# ---------------------------------------------------------------------
# P1 - Your personal values
# ---------------------------------------------------------------------
# Given: this takes the last 4 characters of the student number and turns
# them into a whole number. Example: "2026-12345" gives t = 2345.
t = int(student_number[-4:])

L = 10 + t % 11         # DONE block length in cm (see the handout)
stock = 10 + t % 21     # DONE number of blocks available (see the handout)

# ---------------------------------------------------------------------
# P2 - Input check (one True/False expression, no "if" here)
# ---------------------------------------------------------------------
input_ok = 0 <= target <= 3 * L # DONE input is okay between 0 and 3 * L

# ---------------------------------------------------------------------
# P3 - Simulation (loops)
# These four variables already hold the answer for an INVALID target.
# Change them only inside the "if input_ok:" block.
# ---------------------------------------------------------------------
blocks_needed = 0
blocks_used = 0
overhang = 0.0
status = "INVALID_TARGET"

if input_ok:
    blocks_needed = 0
    needed_overhang = 0.0

    # DONE LOOP 1. Find the total number of blocks needed without stock limit
    while needed_overhang < target:
        blocks_needed += 1
        needed_overhang += L / (2 * blocks_needed)

    # DONE Loop 2 (with the stock limit): stack again from zero blocks and
    blocks_used = 0
    overhang = 0.0

    while overhang < target and blocks_used < stock:
        blocks_used += 1
        overhang += L / (2 * blocks_used)
    

    # TODO: set status to "REACHED" or "OUT_OF_BLOCKS" (see the handout).
    if overhang >= target:
        status = "REACHED"
    else:
        status = "OUT_OF_BLOCKS"

# ---------------------------------------------------------------------
# OUTPUT (given - do not change these 8 lines)
# ---------------------------------------------------------------------
print("t:", t)
print("L:", L)
print("stock:", stock)
print("input_ok:", input_ok)
print("blocks_needed:", blocks_needed)
print("blocks_used:", blocks_used)
print("overhang:", round(overhang, 4))
print("STATUS:", status)
