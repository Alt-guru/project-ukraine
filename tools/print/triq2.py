import math
def arcs(h=0.78,n=300,rot=-90):
    T=[(math.cos(math.radians(rot+120*k)),math.sin(math.radians(rot+120*k))) for k in range(3)]
    A=[]
    for k in range(3):
        P,Q=T[k],T[(k+1)%3]
        M=((P[0]+Q[0])/2,(P[1]+Q[1])/2);c=math.dist(P,Q)
        ml=math.hypot(*M);u=(-M[0]/ml,-M[1]/ml)          # bow toward and past the centre
        R=(c*c/4+h*h)/(2*h);C=(M[0]+u[0]*(h-R),M[1]+u[1]*(h-R))
        a1=math.atan2(P[1]-C[1],P[0]-C[0]);a2=math.atan2(Q[1]-C[1],Q[0]-C[0])
        B=(M[0]+u[0]*h,M[1]+u[1]*h);ab=math.atan2(B[1]-C[1],B[0]-C[0])
        d=(a2-a1+math.pi)%(2*math.pi)-math.pi;db=(ab-a1+math.pi)%(2*math.pi)-math.pi
        if not (0<db<d or d<db<0): d=d-2*math.pi if d>0 else d+2*math.pi
        A.append([(C[0]+R*math.cos(a1+d*i/n),C[1]+R*math.sin(a1+d*i/n)) for i in range(n+1)])
    return A
def inter(p,q,r,s):
    d=(q[0]-p[0])*(s[1]-r[1])-(q[1]-p[1])*(s[0]-r[0])
    if abs(d)<1e-12:return None
    t=((r[0]-p[0])*(s[1]-r[1])-(r[1]-p[1])*(s[0]-r[0]))/d;u=((r[0]-p[0])*(q[1]-p[1])-(r[1]-p[1])*(q[0]-p[0]))/d
    return (t,u) if 0<=t<1 and 0<=u<1 else None
def mark(cols,size=200,sw=0.11,gap=0.06,h=0.78,pad=1.22,**kw):
    A=arcs(h=h)
    passes=[]  # (global param, arc, index-float, crossing id)
    cid=0
    for i in range(3):
        for j in range(i+1,3):
            for a in range(len(A[i])-1):
                for b in range(len(A[j])-1):
                    r=inter(A[i][a],A[i][a+1],A[j][b],A[j][b+1])
                    if r and not ((a<5 or a>len(A[i])-6) and (b<5 or b>len(A[j])-6)):
                        passes+= [(i+(a+r[0])/len(A[i]),i,a+r[0],cid,j,b+r[1]),(j+(b+r[1])/len(A[j]),j,b+r[1],cid,i,a+r[0])];cid+=1
    passes.sort()
    under=[p for n,p in enumerate(passes) if n%2==1]
    # sanity: each crossing exactly one under
    assert sorted(p[3] for p in under)==list(range(cid)),"not alternating"
    s=size/(2*pad);o=size/2;out=[]
    for k in range(3):
        P=A[k];cum=[0.0]
        for i in range(len(P)-1):cum.append(cum[-1]+math.dist(P[i],P[i+1]))
        cuts=[]
        for g,arc,t,c,oarc,ot in under:
            if arc!=k:continue
            i0=int(t);pos=cum[i0]+(t-i0)*(cum[i0+1]-cum[i0])
            Q=A[oarc];j0=int(ot)
            v1=(P[i0+1][0]-P[i0][0],P[i0+1][1]-P[i0][1]);v2=(Q[j0+1][0]-Q[j0][0],Q[j0+1][1]-Q[j0][1])
            sn=abs(v1[0]*v2[1]-v1[1]*v2[0])/(math.hypot(*v1)*math.hypot(*v2))
            hlen=(sw/2+gap)/max(sn,0.5);cuts.append((pos-hlen,pos+hlen))
        cur=[];pieces=[]
        for i,pt in enumerate(P):
            if any(lo<=cum[i]<=hi for lo,hi in cuts):
                if len(cur)>1:pieces.append(cur)
                cur=[]
            else:cur.append(pt)
        if len(cur)>1:pieces.append(cur)
        for pc in pieces:
            d="M"+" L".join(f"{o+x*s:.2f},{o+y*s:.2f}" for x,y in pc)
            out.append(f'<path d="{d}" fill="none" stroke="{cols[k]}" stroke-width="{sw*s:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    return "<g>"+"".join(out)+"</g>",cid
if __name__=="__main__":
    g,c=mark(["#2f6fd0","#2f6fd0","#e0103a"]);print("crossings",c)
