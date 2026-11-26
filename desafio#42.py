reta_a = int(input('Digite o primeiro segmento: '))
reta_b = int(input('Digite o segundo segmento: '))
reta_c = int(input('Digite o terceiro segmento: '))

print('======= ANALIZADOR DE TRIÂGULOS ========')


if reta_a < (reta_b + reta_c) and reta_b < (reta_a + reta_c) and reta_c <(reta_b + reta_a):
    print('Os segmentos digitados podem formar um triângulo!')
    if reta_a == reta_b == reta_c:
        print('Este triângulo é um triângulo EQUILÁTERO!')
    elif reta_c == reta_b or reta_c == reta_a or reta_a == reta_b:
        print('Este triângulo é um triângulo ISÓSCELES!')
    elif reta_a != reta_b != reta_c:
        print('Este é um triângulo ESCALENO!')
else: 
    print('Os segmentos digitados não podem formar um triângulo!')
