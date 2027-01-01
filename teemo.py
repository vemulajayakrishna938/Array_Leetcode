class Solution:
    def findPoisonedDuration(self, timeSeries, duration):
        total = 0

        for i in range(len(timeSeries)):
            if i == len(timeSeries) - 1:
                total += duration
            else:
                total += min(timeSeries[i + 1] - timeSeries[i], duration)

        return total
# Function calling
obj = Solution()

timeSeries = [1,2,3,4,5,8]
duration = 2

answer = obj.findPoisonedDuration(timeSeries, duration)

print("Total Poisoned Duration:", answer)