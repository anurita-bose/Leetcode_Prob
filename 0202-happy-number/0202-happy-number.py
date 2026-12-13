class Solution(object):
    def isHappy(self, n):
        seen = set()
        while n!=1:
            if n in seen:
                return False
            seen.add(n)
            total = 0
            for digit in str(n):
                total+=int(digit)**2 #convert again in int(typecast) ** fr power then added in total(0) --- += chnge hoth rahin value
            n = total
        return True
                
            
