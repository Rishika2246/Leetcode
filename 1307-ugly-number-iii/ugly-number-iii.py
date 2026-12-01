class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        return bisect_left(range(2*10**9),1,key=lambda m:
            m//a+m//b+m//c-m//lcm(a,b)-m//lcm(a,c)-m//lcm(b,c)+m//lcm(a,b,c)>=n)