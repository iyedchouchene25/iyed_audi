from random import *
pc=randint(1,3)
if pc==1:
    pc="cailloux"
elif pc==2:
    pc ="feuille"
else:
    pc="ciseaux"
print("le pc a choisi")
vp=0
vpc=0
while not (vp==3 or vpc==3):
    p=input("veuillez choisir cailloux, feuille ou ciseaux: ")
    if p=="cailloux" and pc=="feuille":
        print("le pc a gagné")
        vpc=vpc+1
        print(vp," - ",vpc)
    elif p=="cailloux" and pc=="ciseaux":
        print("victoire")
        vp=vp+1
        print(vp," - ",vpc)
    elif p=="ciseaux" and pc=="feuille":
        print("victoire")
        vp=vp+1
        print(vp," - ",vpc)
    elif p=="ciseaux" and pc=="cailloux":
        print ("le pc a gagné")
        vpc=vpc+1
        print(vp," - ",vpc)
    elif p=="feuille" and pc=="cailloux":
        print ("victoire")
        vp=vp+1
        print(vp," - ",vpc)
    elif p=="feuille" and pc=="ciseaux":
        print ("le pc a gagné")
        vpc=vpc+1
        print(vp," - ",vpc)