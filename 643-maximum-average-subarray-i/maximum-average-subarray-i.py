class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        curr=sum(nums[0:k])
        maxi=curr
        i,j=0,k
        while j<=len(nums)-1:
            curr= curr + nums[j]- nums[i]
            if curr>maxi:
                maxi=curr
            i+=1
            j+=1
        
        return maxi/k