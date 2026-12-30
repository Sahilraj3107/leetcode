class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        cnt =0
        for i in range(n):
            compare = arr[i]
            isunique = True
            for j in range(n):
                if i==j:
                    continue
                if arr[j]==compare:
                    isunique =False
                    break
            if isunique:
                cnt+=1
                if cnt==k:
                    return compare
        return ""                
                