class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        maxword=0
        for s in sentences:
            words=s.split(" ")
            c= len (words)
            if c>maxword:
                maxword=c
        return maxword
        