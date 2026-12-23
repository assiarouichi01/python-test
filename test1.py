name = "assia"
print (name  , end="")
x=2
y=5
print(x+y)
for i in [0,1,2]:
 print("valeur:" , i)
print("Fin")

a=list(range(0,10))
print(a)
b=list(range(5,20,3)) #le nombre 5 est le dépars de la listte et 20 l'ecsrimité et 3c'est le pas la marche
print(b)
print(len(b))
print(len(a))

arr = [3, 4, 5]
arr[1] = "oussama"

print(arr)
n =5
print("entrer des variables", n , "fois")
for i in range(n):
 x=int(input("donner un valeur: "))
 if x> 0 :
      print("positif.")
 else:
       print("négatif.")