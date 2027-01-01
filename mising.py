

#Brute Force
class sloution:
    def missingValues(target,nums):
        result=[]
        for i in range(1,len(nums)+1):
            if i not in result:
                result.append(i)
        return result
nums=[2,4,7,9,0]
obj=sloution()
result=obj.missingValues(nums)
print(result)

#HashSet



class solution:
    def missingvalues(self,nums):
        seen=set(nums)
        results=[]

        for i in range(1,len(nums)+1):
            if i not in seen:
                result.append(i)
        return result
nums=[2,4,7,9,0]
obj=sloution()
result=obj.missingValues(nums)
print(result)



#sorting


class Solution:
    def findDisappearedNumbers(self, nums):
        arr = sorted(nums)

        result = []
        expected = 1

        for num in arr:
            if num == expected:
                expected += 1

            elif num > expected:
                result.extend(range(expected, num))
                expected = num + 1

        result.extend(range(expected, len(nums) + 1))

        return result
nums=[2,4,7,9,0]
obj=sloution()
result=obj.missingValues(nums)
print(result)
