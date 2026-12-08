
# Alpha Beta Pruning

tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

pruned = []

def get_leaves(node, path):
    if isinstance(node, int):
        return [(path, node)]

    result = []
    for i, child in enumerate(node):
        result.extend(get_leaves(child, path + [i]))
    return result

def alpha_beta(node, alpha, beta, maximizing, path="Root"):
    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(
                child, alpha, beta, False, path + "-" + str(i)
            ))
            alpha = max(alpha, value)

            if alpha >= beta:
                for j in range(i + 1, len(node)):
                    pruned.extend(get_leaves(node[j], [path, j]))
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(
                child, alpha, beta, True, path + "-" + str(i)
            ))
            beta = min(beta, value)

            if alpha >= beta:
                for j in range(i + 1, len(node)):
                    pruned.extend(get_leaves(node[j], [path, j]))
                break

        return value


result = alpha_beta(tree, float('-inf'), float('inf'), True)

print("Root Node Value:", result)
print("Pruned Nodes:")

for path, value in pruned:
    print(value)
