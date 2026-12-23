class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # #approach 1 BF:
        # if len(s)!=len(t):
        #     return False
        # #sort and compare both string by string
        # return sorted(s)==sorted(t)
        # # TC, SC: O(nlogn, O(n))
        #Approach 2: Freq match
        # if len(s)!=len(t):
        #     return False
        # alphabets=[0]*27
        # for char_s, char_t in zip(s,t):
        #     alphabets[ord(char_s)-ord('a')]+=1
        #     alphabets[ord(char_t)-ord('a')]-=1
        # return all(freq==0 for freq in alphabets )
        # # return False
        #TC, SC: O(n), O(1)

        


        