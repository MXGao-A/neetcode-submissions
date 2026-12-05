class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals_sorted=sorted(intervals,key=lambda x:x[0])
        cur_interval_start,cur_interval_end=intervals_sorted[0][0],intervals_sorted[0][1]
        ans=[]
        for start,end in intervals_sorted[1:]:  
            if start<=cur_interval_end:
                cur_interval_end=max(end,cur_interval_end)
            elif start>cur_interval_end:
                ans.append([cur_interval_start,cur_interval_end])
                cur_interval_start=start
                cur_interval_end=end
        ans.append([cur_interval_start,cur_interval_end])
        return ans
