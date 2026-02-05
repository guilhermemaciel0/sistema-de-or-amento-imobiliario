class Imovel():
    def __init__(self, tipo_imovel, qtd_quartos, garagem, criancas, vaga_estudio):
        self.tipo = tipo_imovel
        self.quartos = qtd_quartos
        self.garagem = garagem
        self.criancas = criancas
        self.vagas = vaga_estudio

    def calcular_aluguel(self):
        valor = 0

        #Valor base da mensalidade
        if self.tipo == "1":
            valor = 700

        elif self.tipo == "2":
            valor = 900
        
        elif self.tipo == "3":
            valor = 1200
    
        #Acréscimos por quartos
        if self.tipo == "1" and self.quartos == 2:
            valor += 200
        
        elif self.tipo == "2" and self.quartos == 2:
            valor += 250

        #Garagem
        if self.garagem and self.tipo in ["1", "2"]:
            valor += 300
        
        #Estúdio - vagas
        if self.tipo == "3":
            if self.vagas >= 2:
                valor += 250
                if self.vagas > 2:
                    valor += (self.vagas - 2) * 60

        #Desconto de apt sem crianças
        if self.tipo == "1" and not self.criancas:
            valor *= 0.95

        return round(valor, 2)