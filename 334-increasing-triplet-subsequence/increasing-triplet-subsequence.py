class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        s=float('inf')
        g=float('inf')
        for i in nums:
            if i<=s:
                s=i
            elif i<=g:
                g=i
            else:
                return True
        return False