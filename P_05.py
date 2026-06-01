sub1 = int(input("enter marks of sub1:"))
sub2 = int(input("enter marks of sub2:"))
sub3 = int(input("enter marks of sub3:"))
sub4 = int(input("enter marks of sub4:"))
sub5 = int(input("enter marks of sub5:"))

total = sub1+sub2+sub3+sub4+sub5
avg = total/5

print(avg)
if (avg >= 90 and avg <= 100):
    print("the grade is = O")
    