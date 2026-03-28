#!/usr/bin/env python3
"""kruskal_mst - Kruskal's minimum spanning tree algorithm."""
import sys, random

class UF:
    def __init__(self,n): self.p=list(range(n)); self.r=[0]*n
    def find(self,x):
        while self.p[x]!=x: self.p[x]=self.p[self.p[x]]; x=self.p[x]
        return x
    def union(self,x,y):
        rx,ry=self.find(x),self.find(y)
        if rx==ry: return False
        if self.r[rx]<self.r[ry]: rx,ry=ry,rx
        self.p[ry]=rx
        if self.r[rx]==self.r[ry]: self.r[rx]+=1
        return True

def kruskal(n, edges):
    edges.sort(key=lambda e:e[2])
    uf=UF(n); mst=[]; cost=0
    for u,v,w in edges:
        if uf.union(u,v): mst.append((u,v,w)); cost+=w
        if len(mst)==n-1: break
    return mst, cost

def demo():
    n=7
    edges=[(0,1,7),(0,3,5),(1,2,8),(1,3,9),(1,4,7),(2,4,5),(3,4,15),(3,5,6),(4,5,8),(4,6,9),(5,6,11)]
    print(f"Graph: {n} nodes, {len(edges)} edges")
    mst, cost = kruskal(n, edges)
    print(f"\nMST ({len(mst)} edges, cost={cost}):")
    for u,v,w in mst: print(f"  {u} -- {v} (weight {w})")

def random_graph(n=10, density=0.4):
    edges=[]
    for i in range(n):
        for j in range(i+1,n):
            if random.random()<density: edges.append((i,j,random.randint(1,50)))
    mst,cost=kruskal(n,edges)
    print(f"Random graph: {n} nodes, {len(edges)} edges")
    print(f"MST: {len(mst)} edges, cost={cost}")
    for u,v,w in mst: print(f"  {u}--{v} w={w}")

def main():
    args=sys.argv[1:]
    if not args or args[0]=='demo': demo()
    elif args[0]=='random': random_graph(int(args[1]) if len(args)>1 else 10)

if __name__=='__main__': main()
