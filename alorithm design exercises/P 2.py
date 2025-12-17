class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, val):
        self.heap.append(val)
        self.siftup(len(self.heap) - 1)

    def pop(self):
        if not self.heap:
            return None
        self.swap(0, len(self.heap) - 1)
        min_val = self.heap.pop()
        self.siftdown(0)
        return min_val


    def siftup(self, i):
        parent = (i - 1) // 2
        while i > 0 and self.heap[parent] > self.heap[i]:
            self.swap(parent, i)
            i = parent
            parent = (i - 1) // 2

    def siftdown(self, i):
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2

        n = len(self.heap)

        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left
        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != i:
            self.swap(i, smallest)
            self.siftdown(smallest)

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def __len__(self):
        return len(self.heap)


class FindMerge:
    def __init__(self, size):
        self.parent = [i for i in range(size)]
        self.height = [0] * size

    def find_node(self, node):
        while self.parent[node] != node:
            self.parent[node] = self.parent[self.parent[node]]
            node = self.parent[node]
        return node

    def merge_node(self, a, b):
        rootA = self.find_node(a)
        rootB = self.find_node(b)
        if rootA == rootB:
            return False
        if self.height[rootA] < self.height[rootB]:
            self.parent[rootA] = rootB
        elif self.height[rootA] > self.height[rootB]:
            self.parent[rootB] = rootA
        else:
            self.parent[rootB] = rootA
            self.height[rootA] += 1
        return True


def kruskal_mst(num_nodes, edge_list):
    fm = FindMerge(num_nodes)
    total_weight = 0
    edges_used = 0

    min_heap = MinHeap()
    for edge in edge_list:
        min_heap.push(edge)

    while len(min_heap) > 0 and edges_used < num_nodes - 1:
        weight, x, y = min_heap.pop()
        if fm.merge_node(x, y):
            total_weight += weight
            edges_used += 1

    return total_weight


def prim_mst(num_nodes, edge_list):
    g = [[] for _ in range(num_nodes)]
    for w, x, y in edge_list:
        g[x].append([w,y])
        g[y].append([w,x])

    visited = [False] * num_nodes
    min_heap = MinHeap()
    min_heap.push((0, 0))  # (وزن، راس شروع)
    total_weight = 0
    count = 0

    while len(min_heap) > 0 and count < num_nodes:
        weight, x = min_heap.pop()
        if visited[x]:
            continue
        visited[x] = True
        total_weight += weight
        count += 1

        for w, y in g[x]:
            if not visited[y]:
                min_heap.push((w, y))

    return total_weight





while True:
    try:
        n = int(input("تعداد راس ها را وارد کنید:\n"))
        if n <= 0:
            print("تعداد راس ها باید بزرگتر از صفر باشد")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا عدد صحیح وارد کنید")


while True:
    try:
        m = int(input("تعداد یال ها را وارد کنید:\n"))
        if m < 0:
            print("تعداد یال ها باید بزرگتر از صفر باشد")
            continue
        break
    except ValueError:
        print("ورودی نامعتبر است. لطفا عدد صحیح وارد کنید")

edges = []
print(f"لطفا {m} یال وارد کنید:")

for i in range(m):
    print(f"یال شماره {i+1}:")
    while True:
        try:
            w = int(input("  وزن یال را وارد کنید: "))
            if w < 0:
                print("وزن نباید منفی باشد.")
                continue
            break
        except ValueError:
            print("ورودی نامعتبر است. لطفا عدد صحیح وارد کنید")

    while True:
        try:
            x, y = map(int, input("  یال بین کدام دو گره است؟ (عدد دو راس را با فاصله وارد کنید): ").split())
            if x < 0 or x >= n or y < 0 or y >= n:
                print(f"شماره راس ها باید بین 0 تا {n - 1} باشند")
                continue
            break
        except ValueError:
            print("ورودی نامعتبر است. لطفا دو عدد صحیح وارد کنید")

    edges.append((w, x, y))


kruskal_res = kruskal_mst(n, edges)
prim_res = prim_mst(n, edges)

print(f"مجموع وزن درخت پوشای کمینه با کراسکال: {kruskal_res}")
print(f"مجموع وزن درخت پوشای کمینه با پریم: {prim_res}")
