class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq={}
        for i in s:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        if len(freq)<=k:
            return 0
        arr=list(freq.values())
        arr.sort()
        ans=0
        for i in range(len(arr)-k):
            ans+=arr[i]
        return ans
        
