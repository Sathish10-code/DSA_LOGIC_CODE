class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        for i in sorted(bulbs):
            if i not in d:
                d[i]=0
            d[i]+=1
        l =[]
        for k,i in d.items():
            if i%2!=0:
                l.append(k)
        return l            