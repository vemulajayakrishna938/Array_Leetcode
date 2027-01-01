#Greedy + Two Pointers (Best Method)


class sloution():
    def findthecookies(self,g,s):
        g.sort()
        s.sort()

        i=0
        j=0

        count=0

        while i<len(g) and j<len(s):
            if s[j]>=g[i]:
                count +=1
                i+=1
                j+=1
            else:
                j+=1
        return count
g=[1,2,3,4,5]
s=[1,1,2,4,3,3]
object=sloution()
result=object.findthecookies(g,s)
print(result)