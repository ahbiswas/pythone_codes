def magic_square():
    matrix=[]
    for i in range (3):
        row=[]
        for j in range(3):
            k=int(input(f"Enter element [{i}][{j}]: "))
            row.append(k)
        matrix.append(row)
    print("\nThe original matrix is :")
    for row in matrix:
        print(row)
    m1=sum(matrix[0])
    m2=sum(matrix[1])
    m3=sum(matrix[2])
    print(m1,m2,m3)
    n1 , n2 , n3 ,dia= 0, 0, 0 ,0
    for i in range(3):
        n1+=(matrix[i][0])
        n2+=(matrix[i][1])
        n3+=(matrix[i][2])
    
        for j in range(3):
            if i==j:
                dia+=matrix[i][j]
    print(n1,n2,n3,dia)
    if m1==m2==m3==n1==n2==n3==dia:
        print("Magic Square.")
    else:
        print("not Magic Square.")
    
if __name__=="__main__":
    magic_square()