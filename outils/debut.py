"""Passe l'écran-titre et le prologue, puis enregistre /tmp/debut.st, point de départ de parcours.py."""
import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from essai import *
g=Partie(); I=[]
g.t(400); I.append(g.photo('/tmp/a.png',2))
g.b('start'); g.t(120); I.append(g.photo('/tmp/a.png',2))
g.b('a'); g.t(200); I.append(g.photo('/tmp/a.png',2))
seen=''
for i in range(400):
    g.b('a',4,20)
    if 'AUTRE NOM' in ''.join(g.ecran()): g.b('down'); g.t(10)
    x=g.texte()
    if x!=seen: seen=x; print(i,x)
    if i in (2,4,8,14,20,26,32,38): I.append(g.photo('/tmp/a.png',2))
    if g.carte()!=(0,0): print('carte',g.carte(),g.pos()); break
g.t(200); I.append(g.photo('/tmp/a.png',2))
g.sauve('/tmp/debut.st'); planche(I,'/tmp/p.png')
