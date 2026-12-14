
class Biblioteca:
   bibliotecas = []
   #construtor
   def __init__(self, nome):
       self.nome = nome
       self._ativo = False  #quando colocas _ significa alterou para visibbilidade privado
       #adicionar na lista de biblioteca
       Biblioteca.bibliotecas.append(self)
   
   def __str__(self):
       return self.nome
   
   def listar_biblioteca():
       for biblioteca in Biblioteca.bibliotecas:
           print(f"{biblioteca.nome} | {biblioteca.ativo}")
   
   #aqui é como usar o metodo set
   def alterna_estado(self):
       self._ativo = not self._ativo
       
   #usar property é mesmo que usar metodo get em outras linguagens
   @property
   def ativo(self):
        return "ativada" if self._ativo else "desativada"
       

biblioteca_cidade = Biblioteca("Biblioteca da cidade")
biblioteca_shoping = Biblioteca("Biblioteca do Shoping")

print(biblioteca_cidade)
print(biblioteca_shoping)
#aleternando os estados 
biblioteca_cidade.alterna_estado()
biblioteca_shoping.alterna_estado()

Biblioteca.listar_biblioteca()
    


