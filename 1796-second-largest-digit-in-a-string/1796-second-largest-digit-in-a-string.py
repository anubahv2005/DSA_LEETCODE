class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        dig=[]
        for i in s:
            if i.isdigit():
                if int(i) not in dig:
                    dig.append(int(i))
        if len(dig)==0:
            return -1
        else:
            first=dig[0]
            second=-1
            for i in dig:
                if i>first:
                    second=first
                    first=i
                elif i>second and i<first:
                    second=i
        return second
        