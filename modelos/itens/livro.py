from modelos.itens.item_biblioteca import ItemBiblioteca

class Livro(ItemBiblioteca):
    def __init__(self, titulo, autor, preco, isbn):
        #pegar os dados do construtor da superclass
        super().__init__(titulo, autor, preco)
        #o isbn é caracteristico do Livro
        self.isbn = isbn
        
    