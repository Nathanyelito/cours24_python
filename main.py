#Main
import src.tools as t
t.save_data("WRITE ACCES : Test 1", "data/data.txt")
t.add_data("WRITE ACCES : Test 1", "data/data.txt")
lines = t.load_data("data/data.txt")


for i in range(len(lines)):
    print(f"{i} : {lines[i]}", end="")
