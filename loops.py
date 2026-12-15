# items=(1,2,3,4,5)
# items="python"
# for i in items:
#     print(f"round: {i}")

# for i in range(10):
#     print(f"round: {i}")

# for j in range(1,10,2):
#     print(f"odd number{j} ")

# marks performance
# marks=[98,89,79,67,99]
# total=0
# for mark in marks:
#     total+=mark
#     print(f"current total:",total)
# print(f"final total:",total)    


# files=[' Report.csv ','DATA.csv ', ' final.TXT']
# for file in files:
#     file = file.strip().lower().replace('.txt','.csv')
#     print(f"processing {file}")

# 7 table
# num = 7
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")


# table=10
# for i in range(1,11):
#     print(f"{table}*{i}={table*i}")

# n=6
# for i in range(1,n+1):
#     for j in range(i):
#         print("*",end="")
#     print()   
 
rows =6 #int(input("enter the number:"))

for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)

