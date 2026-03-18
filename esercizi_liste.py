L=[1,2,3,4,5,6]

def filtra_dispari(lista):
    LL = []
    for elem in lista:
      if elem %2 !=0:
        LL.append(elem)
    return LL
print(f'I numeri dispari sono: {filtra_dispari(L)}')


L=[1,3,5,6,8]

def somma_indici_dispari(lista):
   somma =0
   for elem in lista:
     if elem % 2 ==1: 
      somma+=elem
   return somma
print(f'La somma dei numeri dispari è: {somma_indici_dispari(L)}')



L=[1,2,3,4,5,6,7,8]

def spezza_lista(lista, indice):
  uno=L[0:indice]
  due=L[indice:]
  for elem in lista, indice:
   return uno, due
print(f'Spezza lista: {spezza_lista(L,4)}')
   