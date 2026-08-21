print("Enter order of 2-d matrix :")
n=int(input("rows:"))
m=int(input("columns:"))
mat=[]
#order is nXm
for i in range(n):#taking input of the matrix
    row=[]
    print("Enter space separated elements of the matrix row",i+1,":")
    values=input().split()
    row=[int(x) for x in values]
    mat.append(row)

# print("The matrix is:")
# print(mat)
def submatrix(matrix, r):
    m=[]
    k=0
    for i in matrix:
        if k!=r:
         m.append(i[1:])
        k+=1
    return m
def determinant(matrix):
    if(n==m):
        if len(matrix)==1:
            return matrix[0][0]
        else:
            sum=0
            for i in range(len(matrix)):

                sum+=((-1)**i)*matrix[i][0]*determinant(submatrix(matrix,i))
            return sum
    else:
        return False
# print("The determinant of the matrix is:",determinant(mat))
   
def is_invertible(matrix):

    if (determinant(matrix)!=0) and (determinant(matrix) is not False):
        return True
    else:
        return False

def transpose(matrix):
    
    m=[]
    j=0
    for i in range(len(matrix)):
        
        r=[]
        for i in matrix:
            r.append(i[j])
        j=j+1    
        m.append(r)    
    return m
# print("transpose:")
# print(transpose(mat))