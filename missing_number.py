class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        s=sum(nums)
        n=len(nums)
        reqd_sum=n*(n+1)//2
        if reqd_sum-s!=0:
            return reqd_sum-s
        else:
            return 0