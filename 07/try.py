harvest = {}

fileHandle = open("harvest_1080.csv", "r")
rows = fileHandle.readlines()
fileHandle.close()


#==============================================================================
# read_lines
print("read_lines function - finished")
read_line_list =[]
for line in rows:
    line = line.strip()
    row = line.split(",")
    read_line_list.append(row)
print(read_line_list)
print("===============================")
#==============================================================================
#cleaned_list
print("cleaned_list function - finished")
cleaned_list=[]
for word in read_line_list[1:]:
    if len(word) == 4:
        for i in range(4):
            word[i] = word[i].strip()
            if i == 0:
                word[i] = word[i].upper()
            if i == 1:
                word[i] = word[i].title()
                if word[i].count(" ") > 1:
                    word[i] = word[i].split()
                    word[i] = " ".join(word[i])
            if i == 2:
                word[i] = word[i].lower()
                
     
        else:
            for i in range(len(word)):
                word[i] = word[i].strip()
    cleaned_list.append(word)
print(cleaned_list)
print("===============================")
#==============================================================================

#


print("row_problem function - finished")
problem_dict = {}
problem_counter = 1
seen = {}
for list in cleaned_list:

    if len(list) != 4:
        problem_dict[problem_counter] = "wrong field count"
        problem_counter += 1
    else:
        harvest_id,household,crop,qty = list[0], list[1], list[2], list[3]
        if harvest_id == "" or household == "" or crop == "" or qty == "":
            problem_dict[problem_counter] = "missing field"
            problem_counter += 1
        else:
            if qty.isdigit():
                qty = int(qty)
                if qty <= 0:
                    problem_dict[problem_counter] = "bad number"
                    problem_counter += 1
            elif not qty.isdigit():
                problem_dict[problem_counter] = "bad number"
                problem_counter += 1
            if harvest_id in seen:
                problem_dict[problem_counter] = "duplicate id"
                problem_counter += 1
            else:
                seen[harvest_id] = [household,crop,qty]
print("seen: ", seen)
print("problems: ", problem_dict)

print("===============================")



# for line in rows:
#     line = line.strip()
#     row = line.split(",")
#     if(len(row) == 4):
#         harvest_id,household,crop,qty = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip()
#         harvest[harvest_id] = [household,crop,qty]
#         print(harvest[harvest_id])
# find = input("Enter ID: ")
# if find in harvest:
#     print(harvest[find])