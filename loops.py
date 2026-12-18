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
 
# rows =6 #int(input("enter the number:"))

# for i in range(1, rows + 1):
#     print(" " * (rows - i) + "* " * i)


# break statement
# names=['kishore','yamini','priya','sai','','anand']
# for name in names:
#     if name=='':
#         print('empty value detected')
#         break
#     print(f'name ={name}')    

# continue statement
# names=['kishore','yamini','priya','sai','','anand']
# for name in names:
#     if name=='':
#         print('empty value detected')
#         continue
#     print(f'name ={name}') 


# pass
# names=['kishore','yamini','priya','sai','','anand']
# for name in names:
#     if name=='':
#         pass#todo: handle empty value
#     print(f'name ={name}') 

# skip weekends in calendar loop
# days=['monday','tuesday','wednesday','thursday','friday','saturday']
# weekdends=['saturday']
# for day in days:
#     if day in weekdends:
#         continue
#     print(f'working:{day}')

# unsafe data in system
# emails=['anand@gmail.com',
#         'kishore@outlook.de',
#         'anand is boy;',
#          'kishore@email.com' ]
# for email in emails:
#     if ';' in email:
#         print('sql injection:hacker attack')
#         break
#     print(f'processing email:{email}')

#else:
# items=[1,2,3,4]
# for i in items:
#     if i%2==0:

#       print("even nr.found:",i)
#       break
# else:
#     print("loop is completed")  


# task
# file_list=['report.csv','data.xlsx',
#            'summary.docx','report.csv',
#            'data.csv']
# for files in file_list:
#     if not files.endswith('.csv'):
#         if not files.endswith('.docx'):
#             print(f'{files} is not a csv and docx')
#             break
# else:
#     print("all files are unique")

# example
# years=[2004,2005]
# months=['nov','dec']
# days=range(1,30)
# for y in years:
#     for m in months:
#         for d in days:
#             print(f'report_{y}_{m}_{d}.csv')

# while loop
# c=1
# while c<=5:
#     print(c)
#     c+=1


# ans=""
# while ans !="yes":
#     ans=input("do you agree?(yes/no)")
# print("thank you")   


attempts=0
while attempts < 3:
    ans=input("do you agree?(yes/no): ")
    if ans=="yes":
        print("glad we're on the same page")
        break
    attempts+=1
else:
    print("3 strikes . you're out!")    