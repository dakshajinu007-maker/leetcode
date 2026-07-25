class Solution:
    def trap(self, height: List[int]) -> int:
        rp=len(height)-1
        lp=0
        a=0
        left=height[lp]
        right=height[rp]
        while(lp<rp):
            if left<right:
                lp+=1
                left=max(left,height[lp])
                a+=left-height[lp]  
            else:
                rp-=1
                right=max(right,height[rp])
                a+=right-height[rp]
        return a