T = int(input())
N, X, K = map(int, input().split())
for i in range(T):
    Z = int(K/X)
    print(min(N,Z))
    Z = 0