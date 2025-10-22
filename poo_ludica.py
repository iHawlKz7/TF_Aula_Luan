# Classe base: Animal
class Animal:
    def _init_(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def emitir_som(self):
        return "O animal emite um som."

    def apresentar(self):
        return f"Olá, sou {self.nome} e tenho {self.idade} anos."

# Subclasse: Cachorro
class Cachorro(Animal):
    def _init_(self, nome, idade, raca):
        super()._init_(nome, idade)
        self.raca = raca

    def emitir_som(self):
        return "Au! Au!"

    def apresentar(self):
        return f"{super().apresentar()} e sou um {self.raca}."

# Subclasse: Gato
class Gato(Animal):
    def _init_(self, nome, idade, cor_pelo):
        super()._init_(nome, idade)
        self.cor_pelo = cor_pelo

    def emitir_som(self):
        return "Miau!"

    def apresentar(self):
        return f"{super().apresentar()} e tenho pelo {self.cor_pelo}."

# Subclasse: Vaca
class Vaca(Animal):
    def _init_(self, nome, idade, producao_leite_litros):
        super()._init_(nome, idade)
        self.__producao_leite