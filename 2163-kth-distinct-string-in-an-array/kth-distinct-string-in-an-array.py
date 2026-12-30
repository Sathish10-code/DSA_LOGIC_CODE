class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = Counter(arr)
        j=0
        for ke,count in d.items():
            if count==1:
                j+=1
                if k==j:
                    return ke
        return ""