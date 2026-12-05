from collections import deque
class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        min_q=deque()
        max_q=deque()
        left=0
        ans=0
        for right,num in enumerate(nums):
            while min_q and nums[min_q[-1]]>num:
                min_q.pop()
            min_q.append(right)
            while max_q and nums[max_q[-1]]<num:
                max_q.pop()
            max_q.append(right)

            if (nums[max_q[0]]-nums[min_q[0]])<=limit:
                ans=max(ans,right-left+1)
            
            else:
                left+=1
                while min_q and min_q[0]<left:
                    min_q.popleft()
                while max_q and max_q[0]<left:
                    max_q.popleft()
        return ans
