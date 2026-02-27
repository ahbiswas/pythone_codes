def matrix_transpose():
    m=int(input("Enter no of rows : "))
    n=int(input("Enter no of columns : "))
    matrix=[]
    for i in range (m):
        row=[]
        for j in range(n):
            k=int(input(f"Enter element [{i}][{j}]: "))
            row.append(k)
        matrix.append(row)
    print("\nThe original matrix is :")
    for row in matrix:
        print(row)
    transpose=[]
    for i in range(n):
        new_row=[]
        for j in range(m):
            new_row.append(matrix[j][i])
        transpose.append(new_row)
    print("\nThe transpose matrix is :")
    for row in transpose:
        print(row)
    
if __name__=="__main__":
    matrix_transpose()
