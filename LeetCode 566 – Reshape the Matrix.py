class solution():
    def matrixreshape(self,mat,r,c):
        rows=len(mat)
        cols=len(mat[0])

        if rows * cols !=r*c:
            return mat
        result=[]
        temp=[]
        for row in mat:
            for num in row:
                temp.append(num)

                if len(temp)==c:
                    result.append(temp)

                    temp=[]
        return result
mat=[[1,2],[3,4],[5,6]]
r=1
c=3
obj=solution()
answer=obj.matrixreshape(mat,r,c)
print(answer)