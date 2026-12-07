student_number = input()        # text, for example 2026-12345
target = float(input())         # the overhang you want, in cm (may have decimals)

# ---------------------------------------------------------------------
# P1 - Your personal values
# ---------------------------------------------------------------------
# Given: this takes the last 4 characters of the student number and turns
# them into a whole number. Example: "2026-12345" gives t = 2345.
t = int(student_number[-4:])

L = 10 + t % 11         # DONE block length in cm (see the handout)
stock = 10 + t % 21  

print(L)
print(stock)