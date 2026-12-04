class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        sorted_num=sorted(nums)
        left=0
        val=0
        for right in range(len(nums)):
            if (sorted_num[right]-sorted_num[left])<=2*k:
                val=max(val,right-left+1)
            else:
                left+=1
        return val
