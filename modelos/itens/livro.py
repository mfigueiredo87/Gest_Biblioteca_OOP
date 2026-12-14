from modelos.itens.item_biblioteca import ItemBiblioteca

class Livro(ItemBiblioteca):
    def __init__(self, titulo, autor, preco, isbn):
        #pegar os dados do construtor da superclass
        super().__init__(titulo, autor, preco)
        #o isbn é caracteristico do Livro
        self.isbn = isbn
    
    def aplicar_desconto(self):
        self._preco -= (self._preco * 0.10) # aplicar 10% de desconto
        
        
    