class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for c in s: st.pop() if st and abs(ord(st[-1]) - ord(c)) in (1, 25) else st.append(c)
        return "".join(st)