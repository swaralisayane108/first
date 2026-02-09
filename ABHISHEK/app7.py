marks1=float(input("enter marks in subject 1:"))
marks2=float(input("enter marks in subject 2:"))
marks3=float(input("enter marks in subject 3:"))
total= marks1+marks2+marks3
percentage=(total/300)*100
print("Total Marks:",total)
print("percentage:{:.2f}%".format(percentage))
