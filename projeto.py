soma_homens_altura = 0
quantidade_homens = 0
soma_mulheres_altura = 0
quantidade_mulheres = 0
altura_do_grupo = []
quantidade = int(input("Quantas pessoas você vai cadastrar? "))

for i in range(quantidade):
    genero = input("Digite o gênero (H/M): ").upper()
    idade = int(input("Digite a idade: "))
    altura = int(input("Digite as alturas: "))

    if genero == "H":
        soma_homens_altura += altura
        quantidade_homens += 1
        altura_do_grupo.append(altura)
    else:
        soma_mulheres_altura += altura
        quantidade_mulheres += 1
        altura_do_grupo.append(altura)

if quantidade_homens > 0:
    media = soma_homens_altura / quantidade_homens
    print("Média de idade dos homens:", media)

print("No total ",quantidade_mulheres ,"mulheres foram cadastradas" )
print("No total, a maior e menor altura do grupo é: ", (max(altura_do_grupo)))
print("Eis a altura maxima:",max(altura_do_grupo))
print("Eis a altura minima",min(altura_do_grupo))