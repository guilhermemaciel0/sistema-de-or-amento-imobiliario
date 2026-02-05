from imovel import *
from orcamento import *
from colorama import Fore, Style, init

init(autoreset=True)

def menu():
    print(Fore.CYAN + """
        Sistema de Orçamento Imobiliário
          
    [1] - Apartamento
    [2] - Casa
    [3] - Estúdio
            
    """)

    while True:
        try:
            opcao = int(input("Escolha o tipo de imóvel: "))
            if opcao in [1, 2, 3]:
                return opcao
            
            else:
                print(Fore.YELLOW + "Digite 1, 2 ou 3.")

        except ValueError:
            print(Fore.RED + "Digite apenas números.")
    
def escolher_quartos(tipo):
    quartos = 1
    if tipo in [1, 2]:
        while True:
            try:
                quartos = int(input("Quantidade de quartos (1 ou 2): "))
                if quartos in [1, 2]:
                    return quartos

                else:
                    print(Fore.YELLOW + "Digite 1 ou 2.")

            except ValueError:
                print(Fore.RED + "Digite um número.")
    return 1

def escolher_garagem(tipo):
    if tipo in [1, 2]:
        resp = input("Deseja vaga de garagem? (s/n): ").lower()
        return resp == "s"
    return False

def escolher_crianca(tipo):
    if tipo == 1:
        resp = input("Possui crianças? (s/n): ").lower()
        return resp == "s"
    return False

def escolher_vagas_estudio(tipo):
    if tipo == 3:
        while True:
            try:
                vagas = int(input("Quantidade de vagas de estacionamento: "))
                if vagas >= 0:
                    return vagas
                else:
                    print(Fore.YELLOW + "Digite um número válido.")

            except ValueError:
                print(Fore.RED + "Digite um número.")
    return 0

tipo = menu()
quartos = escolher_quartos(tipo)
garagem = escolher_garagem(tipo)
criancas = escolher_crianca(tipo)
vagas = escolher_vagas_estudio(tipo)

imovel = Imovel(str(tipo), quartos, garagem, criancas, vagas)

orcamento = Orcamento(imovel)

valor_aluguel = orcamento.calcular_aluguel()
print(Fore.GREEN + f"\nValor do aluguel mensal: R$ {valor_aluguel:.2f}")

while True:
    try:
        parcelas = int(input("Em quantas vezes deseja parcelar o contrato? (1 a 5 vezes): "))
        valor_parcela = orcamento.parcelar_contrato(parcelas)
        break
    
    except ValueError as e:
        print(Fore.RED + str(e))
    
print(Fore.YELLOW + f"Contrato: {parcelas}x de R$ {valor_parcela:.2f}")

orcamento.gerar_csv(parcelas)
print(Fore.CYAN + "Arquivo 'parcelas.csv' gerado com sucesso!")