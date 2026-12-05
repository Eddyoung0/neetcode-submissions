class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        p = collections.deque()
        l=r=0

        while r < len(nums):
            while p and nums[p[-1]] < nums[r]:
                p.pop()
            p.append(r)

            if l > p[0]:
                p.popleft()
            
            if (r+1) >= k:
                output.append(nums[p[0]])
                l+=1
            r+=1
        return output