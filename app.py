from modelos.biblioteca import Biblioteca
from modelos.itens.livro import Livro
from modelos.itens.revista import Revista


biblioteca_cidade = Biblioteca("Biblioteca da cidade")
biblioteca_shoping = Biblioteca("Biblioteca do Shoping")

livro1 = Livro("A Marca do Poder", "Manuel Armando", 7.500, "0244-915458763")
livro2 = Livro("Victory is mine", "Manuel", 18000, "0244-123654")
revista1 = Revista("Internet das Coisas","Ethan Armando", 5.8, "Quarta")

#passando os descontos
livro1.aplicar_desconto()
revista1.aplicar_desconto()

biblioteca_cidade.adicionar_item(livro1)
biblioteca_cidade.adicionar_item(livro2)
biblioteca_cidade.adicionar_item(revista1)

#aleternando os estados 
# biblioteca_cidade.alterna_estado()
# biblioteca_cidade.receber_avaliacao('Manuel', 9.5)
# biblioteca_cidade.receber_avaliacao('Armando', 6.4)
# biblioteca_cidade.receber_avaliacao('Figueiredo', 6)

def main():
    # Biblioteca.listar_biblioteca()
    print(vars(livro1))
    print(vars(revista1))
    #para exibir
    biblioteca_cidade.exibir_itens()
    
#verificar o ponto de execucao 
if __name__ == "__main__":
    main()
