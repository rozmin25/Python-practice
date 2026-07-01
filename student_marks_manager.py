marks=[]
total=0
n=int(input("Enter the number of subjects :"))
for i in range(n):
    m=int(input("Enter marks : "))
    total=total+m
    marks.append(m)
print(f"marks : {marks}")
print(f"total : {total}")
avg=total/5
print(f"AVERAGE : {avg}")
mx=max(marks)
mn=min(marks)
print(f"MINIMUM MARKS : {mn}")
print(f"MAXIMUM MARKS : {mx}")
if avg>=40:
    print("PASS")
else:
    print("FAIL")