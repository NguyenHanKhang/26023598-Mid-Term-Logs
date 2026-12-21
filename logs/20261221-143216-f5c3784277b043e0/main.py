def is_isomorphic(a, b):
    if len(a) != len(b):
        return False
    mapping = {}
    for i in range(len(a)):
        if a[i] not in mapping and b[i] not in mapping.values():
            mapping[a[i]] = b[i]
        elif a[i] in mapping and mapping[a[i]] == b[i]:
            continue
        else:
            return False
    return True

a, b = input().split()
print(is_isomorphic(a, b))