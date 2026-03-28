#!/usr/bin/env python3
"""Kruskal's minimum spanning tree."""
import sys
class DSU:
    def __init__(self,n): self.p=list(range(n));self.r=[0]*n
    def find(self,x):
        while self.p[x]!=x: self.p[x]=self.p[self.p[x]];x=self.p[x]
        return x
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a==b: return False
        if self.r[a]<self.r[b]: a,b=b,a
        self.p[b]=a
        if self.r[a]==self.r[b]: self.r[a]+=1
        return True
def kruskal(n,edges):
    edges.sort(key=lambda e:e[2])
    dsu=DSU(n);mst=[];cost=0
    for u,v,w in edges:
        if dsu.union(u,v): mst.append((u,v,w));cost+=w
    return mst,cost
def main():
    edges=[(0,1,4),(0,2,3),(1,2,1),(1,3,2),(2,3,4),(3,4,2),(2,4,5)]
    mst,cost=kruskal(5,edges)
    print(f"MST (cost={cost}):")
    for u,v,w in mst: print(f"  {u}--{v} (weight={w})")
if __name__=="__main__": main()
