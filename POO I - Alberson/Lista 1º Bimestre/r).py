v_a = float(input("Digite a quantidade de votos candidato A: "))

v_b = float(input("Digite a quantidade de votos candidato B: "))

v_c = float(input("Digite a quantidade de votos candidato C: "))

b = float(input("Digite a quantidade de votos brancos: "))

n = float(input("Digite a quantidade de votos nulos: "))

t = v_a + v_b + v_c + n + b

print ("Eleitores: ", t)

print ("Votos válidos: ", v_a + v_b + v_c)

print ("Candidato A: ", (v_a / t) *  100, "%")

print ("Candidato B: ", (v_b / t) *  100, "%")

print ("Candidato C: ", (v_c / t) *  100, "%")

print ("Votos nulos: ", (n / t) * 100, "%")

print ("Votos brancos: ", (b / t) * 100, "%")