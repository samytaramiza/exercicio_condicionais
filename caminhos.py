ab = int(input("Digite a Distância entre A e B:"))
ac = int(input("Digite a Distância entre A e C:"))

bd = int(input("Digite a Distância entre B e D:"))
be = int(input("Digite a Distância entre B e E:"))

cf = int(input("Digite a Distância entre C e F:"))
cg = int(input("Digite a Distância entre C e G:"))
print()

caminho1 = ab + bd
caminho2 = ab + be

caminho3 = ac + cf
caminho4 = ac + cg

if (caminho1 < caminho2 and caminho1 < caminho3 and caminho1 < caminho4):
    print("Caminho percorrido: A → B → D")
    print(f"Distância percorrida: {caminho1}")
elif (caminho2 < caminho3 and caminho2 < caminho4):
    print("Caminho percorrido: A → B → E")
    print(f"Distância percorrida: {caminho2}")
elif (caminho3 < caminho4):
    print("Caminho percorrido: A → C → F")
    print(f"Distância percorrida: {caminho3}")
else:
    print("Caminho percorrido: A → C → G")
    print(f"Distância percorrida: {caminho4}")




