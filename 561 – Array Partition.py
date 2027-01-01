class solution():
    def arraypartition(self,nums):
        nums.sort()
        total=0

        for i in range(0,len(nums),2):
            total+=nums[i]
        return total
nums=[1,3,5,7,9,0,2,4,6,8,10]
obj=solution()
results=obj.arraypartition(nums)
print(results)