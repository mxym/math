from labels import frames
from deck import decks,names
S={0,1,6,7}; mats=decks();print(len(mats))
for m in mats:print(*m)
for V,g,F,_ in frames():
 print(*g);print(*F[0]);print(*F[1]);print(*names(V,F[0],S));print(*names(V,F[1],set(range(8))-S))
