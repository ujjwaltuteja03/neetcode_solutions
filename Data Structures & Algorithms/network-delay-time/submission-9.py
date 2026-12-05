class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        nodes = collections.defaultdict(list)
        for u,v,w in times:
            nodes[u].append((v,w))
        
        minH = [[0,k]]
        t = 0
        visit = set()

        while minH:
            w,v = heapq.heappop(minH)
            if v in visit:
                continue
            visit.add(v)
            t = w
            for v2, w2 in nodes[v]:
                if v2 not in visit:
                    heapq.heappush(minH, [w+w2, v2])
        
        return t if len(visit) == n else -1