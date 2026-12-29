from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r = deque()
        d = deque()
        n = len(senate)

        for i in range(n):
            if senate[i] == "R":
                r.append(i)
            else:
                d.append(i)

        while r and d:
            if r[0] < d[0]:
                r.append(r.popleft() + n)
                d.popleft()
            else:
                d.append(d.popleft() + n)
                r.popleft()

        return "Radiant" if r else "Dire"
