class Solution:
    def climbStairs(self, n: int) -> int:
        
        track = {}

        def fibo(n):
        
            if n <= 3:
                track[n] = n
                return n
            
            if n in track:
                return track[n]   
            
            track[n] = fibo(n-1) + fibo(n-2)

            return track[n]


        return fibo(n)
