from modelos.avaliacao import Avaliacao

class Biblioteca:
   bibliotecas = []
   #construtor
   def __init__(self, nome):
       self.nome = nome
       self._ativo = False  #quando colocas _ significa alterou para visibbilidade privado
       self._avaliacao = []
       #adicionar na lista de biblioteca
       Biblioteca.bibliotecas.append(self)
   
   def __str__(self):
       return self.nome
   
   @classmethod #decorator
   def listar_biblioteca(cls):
       print(f"{'Nome da Biblioteca'.ljust(25)} | {'Nota media'.ljust(25)} | {'Status'}")
       for biblioteca in Biblioteca.bibliotecas:
           print(f"{biblioteca.nome.ljust(25)} | {str(biblioteca.media_avaliacoes).ljust(25)} | {biblioteca.ativo}")
   
   #aqui é como usar o metodo set
   def alterna_estado(self):
       self._ativo = not self._ativo
       
   #usar property é mesmo que usar metodo get em outras linguagens
   @property
   def ativo(self):
        return "ativada" if self._ativo else "desativada"
       

    #criar metodo de class/instancia
   def receber_avaliacao(self, cliente, nota):
        avaliacao = Avaliacao(cliente, nota)
        self._avaliacao.append(avaliacao)
    
    #metodo de media avaliacoes
   @property
   def media_avaliacoes(self):
        #verificar se nao tem uma media de avaliacoes
        if not self._avaliacao:
            return '_'
        soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
        media = round(soma /len(self._avaliacao))
        return media
        


