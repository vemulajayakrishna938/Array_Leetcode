class Solution:
    def nextGreaterElement(self, nums1, nums2,):

        stack = []
        hashmap = {}

        for num in nums2:
            while stack and stack[-1] < num:
                hashmap[stack.pop()] = num

            stack.append(num)

        ans = []

        for num in nums1:
            ans.append(hashmap.get(num, -1))

        return ans
nums1 = [4, 1, 2]
nums2 = [1, 3, 4, 2]

obj = Solution()
result = obj.nextGreaterElement(nums1, nums2)

print("Output:", result)
