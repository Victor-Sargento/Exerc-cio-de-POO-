class veiculo ():
    def __init__(self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def retornar_imposto (self):
      imposto = self.preco/100 *10
      return f"O imposto a ser pago é de {imposto}"



class Carro (veiculo):
    def __init__(self, modelo, ano, marca, preco):
          super().__init__(modelo, ano, preco)   
          self.marca = marca      
    
    def retornar_desconto (self):
         desconto = self.preco/100 * 5
         return f"O desconto do carro é de: {desconto}"



class Moto (veiculo):
    def __init__(self, modelo, ano, cilindrada, preco):
        super(). __init__(modelo, ano, preco)
        self.cilindrada =  cilindrada

    def retornar_imposto(self):
       imposto = self.preco/100 *5
       return f"O imposto a ser pago é de {imposto}"
    

carro1 = Carro("Astra",2010,"Chevrolet",35000)    
vilotrolzinha = Moto("VIlotrol",2017,1200,23500)

print(carro1.retornar_imposto())
print(carro1.retornar_desconto())
print()
print(vilotrolzinha.retornar_imposto())