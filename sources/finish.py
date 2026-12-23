"""Post-build: smooth-rendering prep table for an unhinted font, then WOFF2."""
from fontTools.ttLib import TTFont,newTable
from fontTools.ttLib.tables import ttProgram
P='fonts/ttf/Yafta-Regular.ttf'
f=TTFont(P)
g=newTable('gasp'); g.gaspRange={65535:15}; g.version=1; f['gasp']=g
p=ttProgram.Program(); p.fromAssembly(['PUSHW[]','511','SCANCTRL[]','PUSHB[]','4','SCANTYPE[]']); t=newTable('prep'); t.program=p; f['prep']=t
f['head'].flags|=1<<3
m=newTable('meta'); m.data={'dlng':'Arab, Latn','slng':'Arab, Latn'}; f['meta']=m
f.save(P); f=TTFont(P); f.flavor='woff2'; f.save('fonts/webfonts/Yafta-Regular.woff2')
