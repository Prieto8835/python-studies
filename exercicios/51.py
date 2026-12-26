#Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final, mostre os 10 primeiros termos dessa progressão.

primeiro = int(input('Primeiro termo: '))
razão = int(input('Razão: '))
termo = primeiro
for c in range(10):
    print(termo)
    termo += razão
    
 