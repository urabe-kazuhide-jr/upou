# # ACT-04 Leaning Tower of Lire: ACT04_tower.py
# # CMSC 202 Principles of Programming, A.Y. 2026-2027
# #
# # Name: Kazuhide Jr. Urabe
# # Student number: 2026-31080
# #
# # WHAT THIS PROGRAM DOES
# #   It asks for your student number and the overhang you want (in cm),
# #   keeps asking until the overhang is allowed, then stacks blocks ONE AT A
# #   TIME, printing the overhang after each block, until the overhang is
# #   reached or the blocks run out. At the end it reports how many blocks
# #   are needed.
# #
# #   This is YOUR program. It follows YOUR pseudocode (ACT04_design.md).
# #
# # RULES
# #   You MAY use: while, for with range(), if / elif / else, comparison
# #   operators, logical operators (and, or, not), arithmetic, assignment,
# #   and the built-ins input(), int(), float(), round(), print(), range().
# #   Do NOT use: def, class, lambda, lists, sets, dictionaries,
# #   comprehensions, "x if c else y" one-line conditionals, the word "in" to
# #   test membership (the "in" of "for k in range(...)" is fine),
# #   try / except / raise, import (no math module), or any other built-in
# #   such as sum(), min(), max(), abs(), len().
# #
# # HOW TO COMPLETE THIS FILE
# #   1. Replace every "# TODO" with your own code. Add comments that explain
# #      what each part does (documentation is graded).
# #   2. Run the two samples from your design and check that the printed
# #      lines match your hand trace.
# #   3. You may assume every number typed is a valid number. The overhang may
# #      still be negative or too large; your program must ask again.
# #
# # The file already runs. It prints only zeros until you fill it in.

# # ---------------------------------------------------------------------
# # 1. STUDENT NUMBER AND PERSONAL VALUES
# # ---------------------------------------------------------------------
# student_number = input("Enter your student number (for example 2026-12345): ")
# t = int(student_number[-4:])   # last 4 digits, for example 2026-12345 gives 2345

# L = 10 + t % 11         # DONE block length in cm (see the handout)
# stock = 10 + t % 21     # DONE number of blocks available (see the handout)
# largest_allowed_overhang = 3 * L   # DONE largest allowed overhang in cm (see the handout)
# largest_allowed_overhang_checker = True # Added a checker for while loop. break can also be used.

# print("Block length:", L, "cm | Blocks available:", stock)

# # ---------------------------------------------------------------------
# # 2. TARGET OVERHANG (keep asking until it is allowed)
# # ---------------------------------------------------------------------

# # this will keep asking until the value is in allowed range
# while (largest_allowed_overhang_checker):
#     target = float(input("Enter overhang length (cm): "))

#     # accept if target is equal to or greater than zero, and less than or equal to largest_allowed_overhang
#     if 0 <= target <= largest_allowed_overhang:
#         largest_allowed_overhang_checker = False
#     # explain the range, and ask to input another number
#     else:
#         print("Invalid overhang length. Please enter a value between 0 and", largest_allowed_overhang, "cm.")

# # ---------------------------------------------------------------------
# # 3. SIMULATION (one block per pass)
# # ---------------------------------------------------------------------
# blocks = 0
# overhang = 0.0
# print("With 0 blocks, the overhang is 0 cm")

# # continue while there's still blocks, and the target hasn't been reached.
# while blocks < stock and overhang < target:
#     blocks += 1
#     overhang += L / (2 * blocks)
#     print("With", blocks, "blocks, the overhang is", round(overhang, 4), "cm")



# # ---------------------------------------------------------------------
# # 4. RESULT
# # ---------------------------------------------------------------------

# # Check whether the blocks are enough to reach the target
# # if overhang < target, then compute for blocks needed to reach the target
# if (overhang < target):
#     print("Not enough blocks! With all", stock, "blocks the overhang is only ", round(overhang, 4), " cm.")
#     overhang_not_enough_blocks = 0
#     target_not_enough_blocks = target
#     not_enough_blocks = 0
#     while(overhang_not_enough_blocks < target_not_enough_blocks):
#         not_enough_blocks += 1
#         overhang_not_enough_blocks += L / (2 * not_enough_blocks)
#     print("You would need", not_enough_blocks, "blocks for", target_not_enough_blocks, "cm. overhang")
# # else if the target is reached, show the blocks needed to reach the specific overhang.
# else:
#     print("Number of blocks needed for ", target, "cm. overhang: ", blocks)

# ---------------------------------------------------------------------
# 1. RECURSIVE FUNCTIONS
# ---------------------------------------------------------------------

# return the overhang. n, number of blocks, L, length of block
def overhang(n, L):
    if n == 0:                                  # base case, no blocks, no overhang
        return 0.0 
    return overhang(n - 1, L) + L / (2 * n)     # recursive case

# the smallest number of blocks k ≥ n whose overhang is at least target
# target, L, length of block, n, number of blocks
def count_needed(target, L, n):
    if overhang(n, L) >= target:                # base case, if the overhang is already enough, return n
        return n
    return count_needed(target, L, n + 1)       # recursive case

# count_used returns the number of blocks used to reach the target overhang, starting from n blocks. It stops when the overhang is at least the target or when n reaches stock.
def count_used(target, L, stock, n):
    if overhang(n, L) >= target:                # base case, if the overhang is already enough, return n
        return n
    if n >= stock:                              # base case, if the number of blocks used reaches stock, return n
        return n
    return count_used(target, L, stock, n + 1)  # recursive case

# show_blocks prints the overhang for each number of blocks from k to last.
def show_blocks(k, last, L):
    if k > last:                                # base case, if k is greater than last,
        return
    print("With", k, "blocks, the overhang is", round(overhang(k, L), 4), "cm")
    return show_blocks(k + 1, last, L)          # recursive case, print the overhang for k blocks and call show_blocks for k + 1


# ---------------------------------------------------------------------
# 2. STUDENT NUMBER, PERSONAL VALUES, AND TARGET
# ---------------------------------------------------------------------
student_number = input("Enter your student number (for example 2026-12345): ")
t = int(student_number[-4:])   # last 4 digits, for example 2026-12345 gives 2345

L = 10 + t % 11  
stock = 10 + t % 21
largest_allowed_overhang = 3 * L 
largest_allowed_overhang_checker = True

print("Block length:", L, "cm | Blocks available:", stock)

# this will keep asking until the value is in allowed range
while (largest_allowed_overhang_checker):
    target = float(input("Enter overhang length (cm): "))

    # accept if target is equal to or greater than zero, and less than or equal to largest_allowed_overhang
    if 0 <= target <= largest_allowed_overhang:
        largest_allowed_overhang_checker = False
    # explain the range, and ask to input another number
    else:
        print("Invalid overhang length. Please enter a value between 0 and", largest_allowed_overhang, "cm.")

# ---------------------------------------------------------------------
# 3. SIMULATION AND RESULT (use your functions; no loops here)
# ---------------------------------------------------------------------
# DONE: find the number of blocks used with count_used (start at 0 blocks)
last = count_used(target, L, stock, 0)

# DONE: print the "With ... blocks" lines with show_blocks
show_blocks(0, last, L)

# DONE: print the number of blocks needed, or explain that the blocks ran
#       out and how many blocks would be needed (count_needed)
if (overhang(last, L) < target):
    print("Not enough blocks! With all", stock, "blocks the overhang is only ", round(overhang(stock, L), 4), " cm.")
    print("You would need", count_needed(target, L, 0), "blocks for", target, "cm. overhang")

else:
    print("Number of blocks needed for ", target, "cm. overhang: ", last)

# DONE: print the recursion depth of count_used and the most it could be
print("Actual recursion depth:", last + 1)
print("Maximum possible recursion depth", stock + 1)