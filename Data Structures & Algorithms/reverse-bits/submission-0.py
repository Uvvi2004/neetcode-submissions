class Solution:
    def reverseBits(self, n: int) -> int:

        result = ""
        

        while n > 0:
            if n & 1:
                result+="1"
            else:
                result+="0"

            n >>= 1

        while len(result) < 32:
            result += "0"
        
        binary = int(result, 2)



        return binary

