import numpy as np,wave
sr=44100;T=24;n=sr*T;o=np.zeros(n);rng=np.random.default_rng(1)
def add(t,x,g):
    i=int(t*sr);x=x[:max(0,n-i)];o[i:i+len(x)]+=g*x
tt=lambda d:np.arange(int(sr*d))/sr
k=tt(.3);kick=np.sin(2*np.pi*(48*k+9*(1-np.exp(-k*28))))*np.exp(-k*13)
a=tt(.06);hat=np.diff(rng.normal(size=len(a)),prepend=0)*np.exp(-a*70)
c=tt(.2);clap=rng.normal(size=len(c))*np.exp(-c*24)
cuts=[3,6.5,10,14,17,20.5]
for b in range(6,44):
    add(b*.5,kick,.8);add(b*.5+.25,hat,.13)
    if b%2:add(b*.5,clap,.13)
    f=[55,55,65.4,49][(b//4)%4];q=tt(.4)
    for u in(0,.25):add(b*.5+u,np.tanh(2*np.sin(2*np.pi*f*q))*np.exp(-q*8),.2)
for s in np.arange(.35,1.7,.09):add(s,hat[:900],.25)
for s in cuts:
    w=tt(.35);add(s-.35,np.convolve(rng.normal(size=len(w)),np.ones(12)/12,'same')*(w/.35)**3,.55)
    q=tt(.7)
    for f in(220,277.2,329.6):add(s,np.sign(np.sin(2*np.pi*f*q))*np.exp(-q*6),.05)
q=tt(2)
for f in(110,220,277.2,329.6):add(22,np.sin(2*np.pi*f*q)*np.exp(-q*2),.16)
o=np.tanh(o*1.1);o[-sr//2:]*=np.linspace(1,0,sr//2)
w=wave.open("beat.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*.8*32767).astype("<i2").tobytes())
