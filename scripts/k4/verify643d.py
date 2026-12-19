"""Exact arithmetic for Part I of EXTENSION_K4.md (the text reviewed as D). No optimization-sensitive assertions."""
from quart643d import (F,C,check,ranges,finite5,near,sharp,bridge,Wtail,
                      near4,finite4,wdata4,low4,weak4,high4,coarse4)

def verify():
    ranges()
    m5=min(finite5(n) for n in range(56,250))
    e=F('.43')
    hi=F('.79')
    near(5,250,F('.34'),2,hi)
    bridge(5,250,e,hi,list(Wtail(5,250)))
    m=sharp(5,250,e,F(3),F('.9'),F(3),tail=True)[0]
    check(m>0)
    print(5,56,249,m5*10**6//1)
    print(5,250,'inf',m*10**6//1)
    for n in range(50):
        check(coarse4(n)<=F('1.4')*C(n,3),n)
    check(coarse4(50)+1<F('1.4')*C(49,3))
    near4(126,F('.175'),F('.88'))
    m4=min(finite4(n) for n in range(126,340))
    print(4,126,339,m4*10**6//1)
    data=list(wdata4(340,True))
    near4(340,F('.2'),F('.86'))
    high4(340,F('.64'),F('.86'),data)
    u,ex=low4(340,F('.64'),F('.55'),data,True)
    m=weak4(340,F(3),F('.94'),F('1.6'),u,ex,True)
    check(m>0)
    print(4,340,'inf',m*10**6//1)

if __name__=='__main__':
    verify()
