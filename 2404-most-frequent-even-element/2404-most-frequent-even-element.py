class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        max_count = 0
        result = -1
        for num in nums:
            if num %2 ==0:
                count = nums.count(num)
                if count > max_count:
                    max_count = count
                    result = num
                elif count == max_count and num < result-1:
                    result = num
        return result 
        