class Solution:
    def climbStairs(self, n: int) -> int:
        track = {}

        def helper(n):

            if n <= 3:
                track[n] = n

            if n in track:
                return track[n]
            
            else:
                track[n] = helper(n-1) + helper(n-2)

            return track[n]
    
        return helper(n)