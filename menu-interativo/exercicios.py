import math


def ler_real(msg):
    return float(input(msg).replace(",", "."))


def ler_inteiro(msg):
    return int(input(msg))


def bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0


def dias_no_mes(mes, ano):
    if mes in (4, 6, 9, 11):
        return 30
    if mes == 2:
        return 29 if bissexto(ano) else 28
    return 31


def ex01():
    soma = 0
    for peso in range(1, 6):
        n = ler_real(f"Digite o número {peso}: ")
        soma += n * peso
    print(f"Média ponderada: {soma / 15:.2f}")


def ex02():
    raio = ler_real("Informe o raio: ")
    area = math.pi * raio * raio
    print(f"Área do círculo: {area:.2f}")


def ex03():
    n = ler_inteiro("Informe um número de 3 dígitos: ")
    if not 100 <= n <= 999:
        print("Número inválido (precisa ter 3 dígitos).")
        return
    unidade = n % 10
    dezena = (n // 10) % 10
    centena = n // 100
    print(f"Unidade: {unidade} | Dezena: {dezena} | Centena: {centena}")
    print(f"Número invertido: {unidade}{dezena}{centena}")


def ex04():
    capacidade = ler_real("Capacidade do tanque (litros): ")
    litros = ler_real("Litros abastecidos: ")
    km = ler_real("Km percorridos desde o último abastecimento: ")
    if litros <= 0:
        print("Litros abastecidos deve ser maior que zero.")
        return
    consumo = km / litros
    sobra = capacidade - litros
    autonomia = sobra * consumo
    print(f"Consumo: {consumo:.2f} km/l")
    print(f"Combustível restante antes de abastecer: {sobra:.2f} l")
    print(f"Autonomia restante antes do abastecimento: {autonomia:.2f} km")


def ex05():
    print("Data de nascimento")
    dn = ler_inteiro("  Dia: ")
    mn = ler_inteiro("  Mês: ")
    an = ler_inteiro("  Ano: ")
    print("Data atual")
    da = ler_inteiro("  Dia: ")
    ma = ler_inteiro("  Mês: ")
    aa = ler_inteiro("  Ano: ")

    anos = aa - an
    meses = ma - mn
    dias = da - dn
    if dias < 0:
        m_ant = ma - 1 if ma > 1 else 12
        a_ant = aa if ma > 1 else aa - 1
        dias += dias_no_mes(m_ant, a_ant)
        meses -= 1
    if meses < 0:
        meses += 12
        anos -= 1
    print(f"Idade: {anos} anos, {meses} meses e {dias} dias")


def ex06():
    valor = ler_real("Valor da prestação em atraso: ")
    acrescido = valor * 1.10
    desconto = acrescido * 0.10
    final = acrescido - desconto
    prejuizo = valor - final
    print(f"Valor com acréscimo de 10%: {acrescido:.2f}")
    print(f"Desconto de 10%: {desconto:.2f}")
    print(f"Valor final a pagar: {final:.2f}")
    print(f"Prejuízo do comerciante (em relação ao valor original): {prejuizo:.2f}")


def ex07():
    meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
             "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
    m = ler_inteiro("Informe o mês (1 a 12): ")
    if 1 <= m <= 12:
        print(meses[m - 1])
    else:
        print("Mês inválido")


def data_valida(d, m, a):
    if a < 1 or m < 1 or m > 12 or d < 1:
        return False
    return d <= dias_no_mes(m, a)


def ex08():
    d = ler_inteiro("Dia: ")
    m = ler_inteiro("Mês: ")
    a = ler_inteiro("Ano: ")
    print("Data válida" if data_valida(d, m, a) else "Data inválida")


def ex09():

    tabela = {
        1: (19, "Capricórnio", "Aquário"),
        2: (18, "Aquário", "Peixes"),
        3: (20, "Peixes", "Áries"),
        4: (19, "Áries", "Touro"),
        5: (20, "Touro", "Gêmeos"),
        6: (20, "Gêmeos", "Câncer"),
        7: (22, "Câncer", "Leão"),
        8: (22, "Leão", "Virgem"),
        9: (22, "Virgem", "Libra"),
        10: (22, "Libra", "Escorpião"),
        11: (21, "Escorpião", "Sagitário"),
        12: (21, "Sagitário", "Capricórnio"),
    }
    d = ler_inteiro("Dia: ")
    m = ler_inteiro("Mês: ")

    if not data_valida(d, m, 2000):
        print("Data inválida")
        return
    corte, antes, depois = tabela[m]
    print("Signo:", antes if d <= corte else depois)


def ex10():
    idade = ler_inteiro("Informe a idade: ")
    if idade < 0:
        print("Idade inválida")
    elif idade < 16:
        print("Não votante")
    elif idade < 18:
        print("Eleitor facultativo")
    elif idade <= 65:
        print("Eleitor obrigatório")
    else:
        print("Eleitor facultativo")


def ex11():
    paises = []
    for i in range(1, 4):
        print(f"País {i}")
        nome = input("  Nome: ")
        ouro = ler_inteiro("  Medalhas de ouro: ")
        prata = ler_inteiro("  Medalhas de prata: ")
        bronze = ler_inteiro("  Medalhas de bronze: ")
        pontos = ouro * 3 + prata * 2 + bronze
        paises.append((nome, ouro, prata, bronze, pontos))
    paises.sort(key=lambda p: p[4], reverse=True)
    print("\nClassificação olímpica")
    for pos, (nome, o, p, b, pts) in enumerate(paises, start=1):
        print(f"{pos}º {nome} - ouro: {o}, prata: {p}, bronze: {b} -> {pts} pontos")


def ex13():
    a = ler_inteiro("Primeiro número: ")
    b = ler_inteiro("Segundo número: ")
    if a <= 0 or b <= 0:
        print("Informe números inteiros positivos.")
        return
    maior = max(a, b)
    mmc = maior
    while mmc % a != 0 or mmc % b != 0:
        mmc += maior
    print(f"MMC({a}, {b}) = {mmc}")


def ex14():
    a = ler_inteiro("Primeiro número: ")
    b = ler_inteiro("Segundo número: ")
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    print(f"MDC({a}, {b}) = {x}")


def ex15():
    a = ler_inteiro("Dividendo: ")
    b = ler_inteiro("Divisor: ")
    if b == 0:
        print("Divisão por zero não é possível.")
        return
    x, y = abs(a), abs(b)
    q = 0
    while x >= y:
        x -= y
        q += 1
    if (a < 0) != (b < 0):
        q = -q
    print(f"Quociente inteiro: {q}")
    print(f"Resto: {x}")


def ex16():
    base = ler_real("Base: ")
    expoente = ler_inteiro("Expoente inteiro: ")
    if base == 0 and expoente < 0:
        print("Indefinido (zero elevado a expoente negativo).")
        return
    resultado = 1
    for _ in range(abs(expoente)):
        resultado *= base
    if expoente < 0:
        resultado = 1 / resultado
    print(f"{base:g} ^ {expoente} = {resultado:g}")


def ex17():
    t1 = ler_real("Primeiro termo: ")
    t2 = ler_real("Segundo termo: ")
    termos = [t1, t2]
    for _ in range(18):
        termos.append(termos[-1] + termos[-2])
    print(" ".join(f"{t:g}" for t in termos))


def ex18():
    n = ler_inteiro("Valor (-1 para encerrar): ")
    if n == -1:
        print("Nenhum valor informado.")
        return
    menor = maior = n
    while n != -1:
        menor = min(menor, n)
        maior = max(maior, n)
        n = ler_inteiro("Valor (-1 para encerrar): ")
    print(f"Menor: {menor}")
    print(f"Maior: {maior}")


def ex19():
    print(" Fahrenheit | Celsius")
    for f in range(50, 151):
        c = 5 / 9 * (f - 32)
        print(f"{f:>11} | {c:7.2f}")


def ex20():
    graos_casa = 1
    total = 0
    for casa in range(1, 65):
        total += graos_casa
        if casa < 64:
            graos_casa *= 2
    print(f"Grãos na última casa (64): {graos_casa}")
    print(f"Total de grãos esperados pelo monge: {total}")


EXERCICIOS = {
    1: ex01, 2: ex02, 3: ex03, 4: ex04, 5: ex05, 6: ex06,
    7: ex07, 8: ex08, 9: ex09, 10: ex10, 11: ex11,
    13: ex13, 14: ex14, 15: ex15, 16: ex16, 17: ex17,
    18: ex18, 19: ex19, 20: ex20,
}


def main():
    while True:
        print("\n=== Lista de exercícios ===")
        for num, func in EXERCICIOS.items():
            print(f"{num:>2} - Exercício {num}")
        escolha = input("Número do exercício (0 para sair): ").strip()
        if escolha == "0":
            break
        if escolha.isdigit() and int(escolha) in EXERCICIOS:
            print()
            EXERCICIOS[int(escolha)]()
        else:
            print("Exercício inválido.")


if __name__ == "__main__":
    main()
