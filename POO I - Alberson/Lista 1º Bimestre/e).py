v = float(input("Digite o valor total\n"))

tax = float(input("Digite a taxa\n"))

t = float(input("Digite o tempo em meses\n"))

p = v + (v * (tax / 100) * t)

print(f"Valor em atraso: {p}")
                
