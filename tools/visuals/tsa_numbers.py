import numpy as np, math
np.set_printoptions(precision=4, suppress=True)
P=print
P("== MA(2) slide and multiply (1,0.7,-0.2)")
th=np.array([1,0.7,-0.2]); g=[sum(th[j]*th[j+k] for j in range(3-k)) for k in range(3)]+[0]
P("gamma",np.round(g,4),"rho",np.round(np.array(g)/g[0],4))
P("== MA(1) 0.5: gamma0 1.25 g1 0.5 rho1",0.5/1.25)
P("== AR(1) phi=0.7 band ±2sqrt(gamma0)", 2*math.sqrt(1/(1-0.49)))
P("RW ±2sqrt(t) at t=25,50,100",[round(2*math.sqrt(t),2) for t in (25,50,100)])
rng=np.random.default_rng(2024); e=rng.standard_normal((40,100))
rw=np.cumsum(e,axis=1); ar=np.zeros_like(e)
for t in range(100): ar[:,t]=(0.7*ar[:,t-1] if t else 0)+e[:,t]
P("RW sample sd at t=100",rw[:,-1].std().round(3),"AR sd t=100",ar[:,-1].std().round(3),"RW min/max",rw.min().round(2),rw.max().round(2),"AR min/max",ar.min().round(2),ar.max().round(2))
P("AR(1) theory var by t (phi .7):",[round(sum(0.49**j for j in range(t)),3) for t in (1,2,3,5,10,20)])
P("== AR(2) triangle points")
for p1,p2 in [(0.5,0.3),(1.2,-0.5),(-0.6,0.35),(0.8,0.4),(0.3,-1.1),(-0.9,0.3)]:
    r=np.roots([-p2,-p1,1]); m=np.abs(r)
    P((p1,p2),"roots",np.round(r,3),"mod",np.round(np.sort(m)[::-1],3),"complex" if p1*p1+4*p2<0 else "real","stat" if all(m>1) else "NOT")
p1,p2=1.2,-0.5; P("pseudo-period",2*math.pi/math.acos(p1/(2*math.sqrt(-p2))))
P("== AR(2) Yule-Walker example phi=(0.5,0.3): rho1",0.5/(1-0.3)); r1=0.5/0.7; r=[1,r1]
for k in range(2,7): r.append(0.5*r[-1]+0.3*r[-2])
P(np.round(r,4))
P("== ACF shapes lags 1..20")
k=np.arange(1,21)
P("AR .7",np.round(0.7**k,3))
from scipy.special import gamma as G
d=0.4; rho=[G(kk+d)*G(1-d)/(G(kk-d+1)*G(d)) for kk in k]; P("ARFIMA d=.4",np.round(rho,3))
P("AR(2/3) at 10,50,100",[(2/3)**x for x in (10,50,100)]); P("ARFIMA exact at 10,50,100",[round(G(x+d)*G(1-d)/(G(x-d+1)*G(d)),3) for x in (10,50,100)])
P("RW corr sqrt(t/(t+k)) t=100 k=1..20 step5",[round(math.sqrt(100/(100+kk)),3) for kk in (1,5,10,20)])
P("== forecast fan Y=2+0.6Y+a yn=8")
for l in range(1,11):
    f=5+3*0.6**l; v=sum(0.36**i for i in range(l)); P(l,round(f,3),round(v,4),"PI",round(f-1.96*math.sqrt(v),2),round(f+1.96*math.sqrt(v),2))
P("limit ±",1.96*math.sqrt(1.5625),"PI",5-1.96*1.25,5+1.96*1.25)
P("== ES weights alpha=0.3,0.7")
for a in (0.3,0.7): P(a,np.round([a*(1-a)**j for j in range(8)],4))
P("== fractional diff weights d=0.4")
pi=[1.0]
for j in range(1,9): pi.append(pi[-1]*(j-1-d)/j)
P(np.round(pi,4))
P("== R/S example")
y=np.array([2,4,3,5,6,4,7,5]); Z=np.cumsum(y-y.mean()); P(Z,Z.max()-Z.min(),y.std(),(Z.max()-Z.min())/y.std())
P("== periodogram (2,-1,0,-1)")
y=np.array([2,-1,0,-1]); F=np.fft.fft(y); P(np.round(np.abs(F)**2/4,4))
P("== ECM alpha .2, gap 10")
P([round(10*0.8**t,3) for t in range(11)], "half-life",math.log(.5)/math.log(.8))
P("== VAR Phi eig")
Phi=np.array([[0.5,0.2],[0.3,0.4]]); P(np.linalg.eigvals(Phi))
Ps=np.eye(2)
for j in range(6): P(j,np.round(Ps,4).tolist()); Ps=Phi@Ps
P("== ARMA(1,1) psi phi .7 theta .4 (minus)",[1]+[round(0.3*0.7**(j-1),4) for j in range(1,7)])
P("== Airline theta=-.3 Theta=-.5", -0.3/1.09,-0.5/1.25,(-0.3/1.09)*(-0.5/1.25))
P("== seasonal diff ratio MA quarterly")
Y=np.array([30,45,60,35,34,50,66,40,38,56,72,44.]); ma4=np.convolve(Y,np.ones(4)/4,'valid'); c=(ma4[:-1]+ma4[1:])/2; P(ma4,c,np.round(Y[2:10]/c,4))
P("== spurious: independent RWs")
rng=np.random.default_rng(7)
for T in (50,100,500):
    x=np.cumsum(rng.standard_normal(T)); yy=np.cumsum(rng.standard_normal(T))
    X=np.c_[np.ones(T),x]; b,res,_,_=np.linalg.lstsq(X,yy,rcond=None); u=yy-X@b; s2=u@u/(T-2); se=math.sqrt(s2*np.linalg.inv(X.T@X)[1,1]); R2=1-u@u/((yy-yy.mean())@(yy-yy.mean()))
    P(T,"slope",round(b[1],3),"t",round(b[1]/se,2),"R2",round(R2,3))
