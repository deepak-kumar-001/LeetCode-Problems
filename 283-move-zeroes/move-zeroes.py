class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i=0
        w=0
        while i<len(nums):
            if nums[i] != 0:
                nums[w]=nums[i]
                w+=1
            i+=1

        while w<len(nums):
            nums[w]=0
            w+=1