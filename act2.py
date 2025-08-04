rows =int(input("Enter the total number of rows: "))

number =1
print("Floyd's Triangle")

for i in range(rows):
    for j in range(i+1):
        print(number,end=" ")
        number = number +1
        
    print()