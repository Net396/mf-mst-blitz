import glob

# Kruskal over weight-sorted edges with union-find; stops as soon
# as n-1 edges are taken.


def main():
    path = glob.glob("/input/*")[0]
    nums = list(map(int, open(path, "rb").read().split()))
    n_nodes, n_edges = nums[0], nums[1]
    answer = -1
    if n_nodes <= 1:
        answer = 0
    else:
        body = nums[2 : 2 + 3 * n_edges]
        edges = sorted(zip(body[2::3], body[0::3], body[1::3]))
        parent = list(range(n_nodes))
        rank = [0] * n_nodes

        def find(x):
            root = x
            while parent[root] != root:
                root = parent[root]
            while parent[x] != root:
                parent[x], x = root, parent[x]
            return root

        total = 0
        taken = 0
        for w, u, v in edges:
            if u == v:
                continue
            ru, rv = find(u), find(v)
            if ru == rv:
                continue
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            taken += 1
            if taken == n_nodes - 1:
                answer = total
                break

    stem = path.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    with open("/output/" + stem + ".out", "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
