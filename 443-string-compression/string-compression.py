class Solution:
    def compress(self, chars: list[str]) -> int:
        i=0
        w=0
        while i< len(chars):
            char= chars[i]
            count=0

            while i<len(chars) and chars[i]==char:
                count+=1
                i+=1
            chars[w]=char
            w+=1
            if count>1:
                for j in str(count):
                    chars[w]=j
                    w+=1
        return w      