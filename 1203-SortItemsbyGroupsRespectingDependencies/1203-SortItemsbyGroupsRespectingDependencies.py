# Last updated: 12/3/2026, 2:22:23 PM
1class Solution:
2    def set_up(self, n, m, groups, predecessors) : 
3        self.n = n 
4        self.m = m 
5        self.groups = groups 
6        self.P = predecessors
7
8    def process_groups(self) :
9        for gi in range(len(self.groups)) :
10            if self.groups[gi] == -1 : 
11                self.groups[gi] = self.m 
12                self.m += 1 
13
14    def build_graphs(self) : 
15        self.graph_of_items = [[] for _ in range(self.n)]
16        self.indegree_of_items = [0]*self.n
17        self.graph_of_groups = [[] for _ in range(self.m)]
18        self.indegree_of_groups = [0] * self.m
19        for dst in range(self.n) : 
20            for src in self.P[dst] : 
21                self.graph_of_items[src].append(dst)
22                self.indegree_of_items[dst] += 1
23                if self.groups[dst] != self.groups[src] : 
24                    self.graph_of_groups[self.groups[src]].append(self.groups[dst])
25                    self.indegree_of_groups[self.groups[dst]] += 1 
26
27    def get_topological_ordering(self, graph, indegrees) :
28        target = len(graph) 
29        topo_order = []
30        stack = [node for node in range(target) if indegrees[node] == 0] 
31        while stack : 
32            src = stack.pop()
33            topo_order.append(src)
34            for dst in graph[src] : 
35                indegrees[dst] -= 1 
36                if indegrees[dst] == 0 : 
37                    stack.append(dst)
38 
39        return topo_order if len(topo_order) == target else []
40
41    def set_topological_orderings(self) : 
42        self.item_ordering = self.get_topological_ordering(self.graph_of_items, self.indegree_of_items)
43        if len(self.item_ordering) == 0 : 
44            return False 
45        self.group_ordering = self.get_topological_ordering(self.graph_of_groups, self.indegree_of_groups)
46        if len(self.group_ordering) == 0 : 
47            return False 
48        return True 
49
50    def set_inter_group_ordering(self) : 
51        self.inter_group_orderings = collections.defaultdict(list)
52        for dst in self.item_ordering : 
53            self.inter_group_orderings[self.groups[dst]].append(dst)
54
55    def combine_ordered_groups(self) : 
56        self.ordered_groups = []
57        for group in self.group_ordering : 
58            self.ordered_groups += self.inter_group_orderings[group]
59
60    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
61        self.set_up(n, m, group, beforeItems)
62        self.process_groups()
63        self.build_graphs()
64        if self.set_topological_orderings() == False : 
65            return []
66        self.set_inter_group_ordering()
67        self.combine_ordered_groups()
68        return self.ordered_groups