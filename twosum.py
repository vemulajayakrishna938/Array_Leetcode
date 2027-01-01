

#2. HashMap Method
#Concept: Dictionary use chesi numbers and indexes store chestham.


class solution :
    def twosum(self,nums,target):
        seen={}
        for i ,num in enumerate(nums):
            complement=target-num
            if complement in seen:
                return [seen[complement],i]
            seen[num]=i
nums = [2, 7, 11, 15]
target = 9
obj = solution()

result = obj.twosum(nums, target)
print(result)



#1. Brute Force Method
#Concept: Two nested loops use chestham.
def twoSum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
nums = [2, 7, 11, 15]
target = 9
obj = solution()

result = obj.twosum(nums, target)
print(result)

#3. Sorting + Two Pointers Method
#Concept: Array sort chesi left and right pointers use chestham.

def twosum(self,target):
    arr=[(num,i) for i, num in enumerate(nums)]
    arr.sort()

    left=0
    right=len(arr)-1
    while left<right:
        total=arr[left][0]+arr[right][0]
        if total==target:
            return [arr[left][1],arr[right][1]]
        if total == target:
            return [arr[left][1],arr[right][1]]
        elif total<target:
            left +=1
        else:
            right-=1
nums = [2, 7, 11, 15]
target = 9
obj = solution()

result = obj.twosum(nums, target)
print(result)








#Heap Method
import heapq

def twoSum(nums, target):
    heap = []

    for i, num in enumerate(nums):
        heapq.heappush(heap, (num, i))

    left = heapq.heappop(heap)
    right = heapq.heappop(heap)
nums = [2, 7, 11, 15]
target = 9
obj = solution()

result = obj.twosum(nums, target)
print(result)
