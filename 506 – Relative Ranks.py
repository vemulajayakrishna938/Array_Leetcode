class solution():
    def findranks(self,score):
        sorted_score=sorted(score,reverse=True)

        result=[]

        for num in score:
            rank=sorted_score.index(num)+1

            if rank==1:
                result.append("Gold Medal")
            elif rank==2:
                result.append("Silver Medal")
            elif rank==3:
                result.append("Bronze Medal")
            else:
                result.append(str(rank))
        return result
score=[10,12,9,3,5,2]
obj=solution()
results=obj.findranks(score)
print(results)
