num_list = []
par = 0
impar = 0
maior_par = 0
maior_impar = 0
num = int(input("Coloque um numero inteiro e positivo: "))
while num != 0:
    num_list.append(num)
    num = int(input("Coloque um numero inteiro e positivo, para sair coloque 0: "))

for i in range(len(num_list)):
    num_atual = num_list[i]
    if num_atual % 2 == 0:
        par += num_atual
        if num_atual > maior_par:
            maior_par = num_atual
    else:
        impar += num_atual
        if num_atual > maior_impar:
            maior_impar = num_atual
            
print(f"a soma de todos os pares é {par}")
print(f"a soma de todos os impares é {impar}")
print(f"o maior numero par é {maior_par}")
print(f"o maior numero impar é {maior_impar}")