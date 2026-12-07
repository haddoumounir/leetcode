class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        s = list(s)
        for i in range(0, len(s), 2 * k):
            j = min(i + k, len(s)) - 1
            l = i
            while l < j:
                s[l], s[j] = s[j], s[l]
                l += 1
                j -= 1
        return ''.join(s)