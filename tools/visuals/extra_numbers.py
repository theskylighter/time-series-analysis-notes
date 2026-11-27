import numpy as np, math
rng=np.random.default_rng(11)
print("== spurious regression: share |t|>1.96, 2000 reps; median R2")
for T in (20,50,100,500):
    rej=0; R2s=[]
    for _ in range(2000):
        x=np.cumsum(rng.standard_normal(T)); y=np.cumsum(rng.standard_normal(T))
        X=np.c_[np.ones(T),x]; b=np.linalg.lstsq(X,y,rcond=None)[0]; u=y-X@b
        se=math.sqrt(u@u/(T-2)*np.linalg.inv(X.T@X)[1,1]); rej+=abs(b[1]/se)>1.96
        R2s.append(1-u@u/((y-y.mean())@(y-y.mean())))
    print(T, round(rej/2000,3), round(float(np.median(R2s)),3))
print("== same for differenced (control) T=100")
rej=0
for _ in range(2000):
    x=rng.standard_normal(100); y=rng.standard_normal(100); X=np.c_[np.ones(100),x]; b=np.linalg.lstsq(X,y,rcond=None)[0]; u=y-X@b
    se=math.sqrt(u@u/98*np.linalg.inv(X.T@X)[1,1]); rej+=abs(b[1]/se)>1.96
print(rej/2000)
print("== seasonal AR(1)_12 Phi=0.8 rho at 12,24,36", [round(0.8**k,3) for k in (1,2,3)])
print("== airline theta=-0.4 Theta=-0.6 (plus convention)")
th,TH=-0.4,-0.6; r1=th/(1+th*th); r12=TH/(1+TH*TH); print(round(r1,4),round(r12,4),round(r1*r12,4))
print("== MA(1) invertibility pair theta=0.5 vs 2: rho1", 0.5/1.25, 2/5)
print("== unit circle roots examples")
for name,poly in [("AR1 0.7",[ -0.7,1]),("AR(2) 0.5,0.3",[-0.3,-0.5,1]),("AR(2) 1.2,-0.5",[0.5,-1.2,1]),("ARIMA(1,1,1) AR part (1-0.2B)(1-B)",np.polymul([-0.2,1],[-1,1])),("MA 1-0.5B",[-0.5,1])]:
    r=np.roots(poly); print(name, np.round(r,3), np.round(np.abs(r),3))
print("== VAR IRF Phi=[[.5,.2],[.3,.4]] response of y1,y2 to unit e1 shock, j=0..10")
P=np.array([[.5,.2],[.3,.4]]); v=np.array([1.,0]); out=[]
for j in range(11): out.append(np.round(v,4).tolist()); v=P@v
print(out)
print("eigs",np.linalg.eigvals(P), "0.7^j",[round(0.7**j,4) for j in range(6)])
print("== ES alpha=0.3 level update example y=(10,12,11,15,14), s0=10")
s=10; a=0.3
for y in (10,12,11,15,14): s=a*y+(1-a)*s; print(y, round(s,4))
print("== Holt-free: ES weight sums first 8 for 0.3", round(sum(0.3*0.7**j for j in range(8)),4))
print("== ACF for 05_1 slow-decay: RW sample ACF, seed 3, n=200")
rng=np.random.default_rng(3); y=np.cumsum(rng.standard_normal(200)); d=y-y.mean()
acf=[d[:200-k]@d[k:]/(d@d) for k in range(1,21)]; print(np.round(acf,3)); dd=np.diff(y); d=dd-dd.mean(); print("diff acf",np.round([d[:199-k]@d[k:]/(d@d) for k in range(1,11)],3), "band", round(2/math.sqrt(199),3))
