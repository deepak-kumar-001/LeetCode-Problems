class Solution:
    def compress(self, chars: list[str]) -> int:
        l=[]
        for char,group in groupby(chars):
            l.append(char)
            count=len(list(group))
            if count>1:
                l.extend(str(count))
        chars[:]=l
        return len(chars)