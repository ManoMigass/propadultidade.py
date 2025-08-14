N = int(input())
total_idade = 0
total_adultos = 0

for _ in range(N):
    idade = int(input())
    total_idade += idade
    if idade >= 18:
        total_adultos += 1

proporcao = (total_adultos / N) * 100
media = total_idade / N

print(f"{proporcao:.1f}%")
print(f"{media:.1f}")
