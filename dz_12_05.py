# 05 Порядочные списки

N1 = int(input())
N2 = int(input())
seq1 = [int(input()) for _ in range(N1)]
seq2 = [int(input()) for _ in range(N2)]

merged_seq = seq1 + seq2
merged_seq.sort()  # Объединяем и сортируем

print(merged_seq)