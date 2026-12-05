# CMSC 202 LA-07: Messy-CSV Archaeology
# LA07_make_my_csv.py - GIVEN program (you do not write any code in LA-07)
#
# Run this program once and type your student number. It creates your own
# messy harvest file, harvest_NNNN.csv (NNNN = the last 4 digits of your
# student number), in the same folder, and shows every line of it.
# Open the file in a plain text editor (Notepad, TextEdit, VS Code, IDLE)
# to study it. Do not fix or change the file: it is your "dig site".

# ---------------------------------------------------------------------
# GIVEN DATA AND GIVEN FUNCTION (copy exactly; do not change)
# ---------------------------------------------------------------------
ROW_BANK = [
    "H01,Santos,pechay,12",
    " h02 , reyes , Kangkong , 8",
    "H03,DELA CRUZ,talong,",
    "H04,Bautista,OKRA,5kg",
    "H05,garcia,sitaw,7",
    "H06,Mendoza,ampalaya,3,extra",
    "H07, Villanueva ,kamatis, 15 ",
    "h01,Santos,Pechay,12",
    "H08,Ramos,upo,-2",
    "H09,aquino,KALABASA,4",
    "H10,Castillo,mustasa,2.5",
    "H11,dela  cruz,kangkong,9",
    "H12,,okra,6",
    "H13 Santos,talong,10",
    "H14,REYES,pechay,06",
    "H05,Garcia,sitaw,7",
    "H15,Bautista,ampalaya,lima",
    "H16,Mendoza,Kamatis,11",
    "H17,villanueva,upo,0",
    "  H18 ,  Ramos,  sitaw ,5  ",
]

STEPS = [1, 3, 7, 9, 11, 13, 17, 19]

HOUSEHOLDS = ["Santos", "Reyes", "Dela Cruz", "Bautista", "Garcia",
              "Mendoza", "Villanueva", "Ramos", "Aquino", "Castillo"]

CROPS = ["pechay", "kangkong", "talong", "okra", "sitaw",
         "ampalaya", "kamatis", "upo", "kalabasa", "mustasa"]


def make_messy_csv(student_number, filename):
    """GIVEN - do not change.
    Writes your personal messy harvest file named filename and returns
    the list of lines that were written (without the newline characters)."""
    last4 = student_number[-4:]
    t = int(last4)
    start = t % 20
    step = STEPS[(t // 20) % 8]
    gap = 1 + (t // 10) % 9
    lines = ["id,household,crop,qty"]
    for i in range(10):
        lines.append(ROW_BANK[(start + i * step) % 20])
        if i + 1 == gap:
            lines.append("")
    lines.append("s" + last4 + "," + HOUSEHOLDS[int(last4[0])].upper() + ","
                 + CROPS[int(last4[1])] + "," + last4[3])
    lines.append("   ")
    lines.append("S" + last4 + ", " + HOUSEHOLDS[int(last4[2])].lower() + " ,"
                 + CROPS[int(last4[2])].upper() + "," + last4[2])
    f = open(filename, "w")
    for line in lines:
        f.write(line + "\n")
    f.close()
    return lines


# ---------------------------------------------------------------------
# MAIN PROGRAM (you do not need to change anything in this file)
# ---------------------------------------------------------------------
student_number = input("Enter your student number (YYYY-NNNNN): ").strip()
while len(student_number) != 10 or student_number[4] != "-" or \
        not (student_number[:4] + student_number[5:]).isdigit():
    print("That does not look like a student number. Example: 2026-12345")
    student_number = input("Enter your student number (YYYY-NNNNN): ").strip()

filename = "harvest_" + student_number[-4:] + ".csv"
lines = make_messy_csv(student_number, filename)
print()
print("Created", filename, "in the same folder as this program.")
print("Here are its", len(lines), "lines. The [ ] brackets are NOT in the file;")
print("they only show where each line starts and ends, so you can see the spaces.")
print()
number = 1
for line in lines:
    label = "line " + str(number) + ":"
    while len(label) < 9:
        label = label + " "
    print(label + "[" + line + "]")
    number = number + 1
