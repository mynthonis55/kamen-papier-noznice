import random

body_clovek = 0
body_komp = 0


for pokus in range(10):
  
 hrac = input("zadaj moznost kamen papier noznice ")
 pocitac = random.choice(["kamen", "papier", "noznice"])

 

 if hrac == pocitac:
    print("remiza")

 elif hrac == "kamen" and pocitac == "noznice":
      print("bod ma hrac")
      body_clovek += 1

 elif hrac == "noznice" and pocitac == "papier":
      print("bod ma hrac")
      body_clovek += 1

 elif hrac == "papier" and pocitac == "kamen":
      print("bod ma hrac") 
      body_clovek += 1
 else:
         print("bod ma komp")
         body_komp += 1

 print((body_komp),":",(body_clovek))
 if body_clovek == 3:
      print("vyhral clovek")
      break
 elif body_komp == 3:
      print("vyhral komp")
      break