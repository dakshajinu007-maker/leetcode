class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_set=set(nums)
        adder=0
        l=0
        ml=0
        for num in hash_set:
            if (num-1 not in hash_set):
                l=0
                adder=0
                while num+adder in hash_set:
                        l+=1
                        adder+=1
                if l>ml:
                    ml=l
        
        return ml