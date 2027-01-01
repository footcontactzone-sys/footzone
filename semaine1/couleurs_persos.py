"""Sous-titres : Mehdi en blanc et jaune, puis UNE couleur fixe par perso (choisie d'après sa tenue). dit('daron',('TEXTE',taille),…)"""
from moteur import Calque
COUL=dict(daron=(141,247,185),petit_frere=(255,166,64),arbitre=(203,166,255),enzo=(99,228,255),karim=(255,132,132),moussa=(255,164,226),gardien=(206,246,70),yanis=(140,184,255))
def dit(c,*L,y=392,e=1.10,m=1000): return Calque([([(a,COUL[c])],s_) for a,s_ in L],y,ecart=e,maxi=m)
