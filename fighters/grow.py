"""An older model learns new moves: python grow.py OLD.npz OLD_FOLDER NEW.npz. Everything known stays, matched by name; a new move begins as if it were the old one nearest to it"""
import sys,json,pathlib,numpy as np,ring as R
d=dict(np.load(sys.argv[1])); r=np.random.default_rng(3); M=json.loads((pathlib.Path(sys.argv[2])/'moves.json').read_text()); old=[n for n in M if n not in('block','duck')]
PH=['free','wind','rest','stun','guard','under','down','hold','held']; PN=['free','wind','rest','stun','guard','under','raised','back','down','hold','held']; KO=['reach','height','speed','tell','low','high','grab']; KN=KO+['floor','lock','hips']
def names(ph,k,mv): 
    a=[f'me {x}' for x in ph+k]+[f'you {x}' for x in ph+k]; rest=['hp','st','ohp','ost','room','oroom','gap','timer','since']+[f'ema{i}' for i in range(7)]+[f'want{i}' for i in range(7)]+[f'oema{i}' for i in range(7)]+R.TRAITS+[f'fav {m}' for m in mv]+['danger']; return a+rest
O,N=names(PH,KO,old),names(PN,KN,R.NAMES); assert len(O)==d['w0'].shape[0] and len(N)==R.OBS,(len(O),d['w0'].shape,len(N),R.OBS)
at=[N.index(x) for x in O]
for p in('','v'): w=np.zeros((R.OBS,d[p+'w0'].shape[1]),np.float32); w[at]=d[p+'w0']; d[p+'w0']=w
B=['wait','in','out','block','duck','pull']; AO=B+old; AN=B+['shin','sprawl']+R.NAMES
near=dict(shin='block',sprawl='duck',chop='hook',hammer='cross',ridge='hook',spear='straight',push='boot',hip='throw',reap='throw',shoulder='lift',trip='tackle',snap='clinch',choke='waist',guillotine='pin',armbar='pin',triangle='pin',armlock='pin',leglock='pin')
W=np.zeros((d['w2'].shape[0],len(AN)),np.float32); b=np.zeros(len(AN),np.float32); f=np.zeros(R.K,np.float32)
for i,n in enumerate(AN):
    o=AO.index(n if n in AO else near[n]); W[:,i]=d['w2'][:,o]; b[i]=d['b2'][o]
    if n not in AO: W[:,i]+=r.normal(0,.01,len(W)); b[i]-=1.5; f[i-8 if i>7 else 0]=2.5 if i>7 else f[0]
d['w2'],d['b2'],d['f2']=W,b,f; np.savez(sys.argv[3],**d); print('ok',R.K,'moves',R.OBS,'inputs',f)
