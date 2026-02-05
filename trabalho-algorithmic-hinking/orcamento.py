import csv

class Orcamento():
    def __init__(self, imovel):
        self.imovel = imovel
        self.valor_contrato = 2000
    
    def calcular_aluguel(self):
        return self.imovel.calcular_aluguel()
    
    def parcelar_contrato(self,parcelas):
        if parcelas < 1 or parcelas > 5:
            raise ValueError("O contrato só pode ser parcelado de 1 a 5  vezes.")
        return self.valor_contrato / parcelas
    
    def gerar_csv(self, parcelas_contrato, nome_arquivo="parcelas.csv"):
        aluguel = self.calcular_aluguel()
        valor_parcela = self.parcelar_contrato(parcelas_contrato)

        with open(nome_arquivo, "w", newline="", encoding="utf-8") as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(["Mês", "Aluguel", "Parcela do Contrato", "Total do Mês"])

            for mes in range(1, 13):
                contrato = valor_parcela if mes <= parcelas_contrato else 0
                total = aluguel + contrato

                writer.writerow([
                    mes,
                    f"{aluguel:.2f}",
                    f"{contrato:.2f}",
                    f"{total:.2f}"
                ])