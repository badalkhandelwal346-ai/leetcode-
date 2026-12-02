class Solution:
    def partition(self, s: str) -> list[list[str]]:
       
        def isPalidrome(s,i,j):
            if s[i:j+1]==(s[i:j+1][::-1]):
                return True
        arr=[]
        curr=[]
        def f(i):
            if i>=len(s):
                arr.append(curr.copy())
            for j in range(i,len(s)):
                if isPalidrome(s,i,j):
                    curr.append(s[i:j+1])
                    f(j+1)
                    curr.pop()
        f(0)
        return arr    
            