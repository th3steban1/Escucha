#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Figura de saturación de los 5 frames por fuente (participante × fuente)."""
import csv, glob, os, collections
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

DATADIR="/home/user/escucha/salidas/codificacion"
OUT="/home/user/escucha/salidas/matriz/figura-saturacion-frames.png"

ORDER=["Director","Orientadora","Mafalda","ProfJefe","Convivencia",
       "InformeFinal","InformeTaller","NotaCampo01","NotaCampo02"]
SHORT={"Director":"Director","Orientadora":"Orientadora","Mafalda":"Docente\n(Mafalda)",
       "ProfJefe":"Profesor\nJefe","Convivencia":"Docente\nConvivencia",
       "InformeFinal":"Informe\nFinal","InformeTaller":"Informe\nTaller","NotaCampo01":"Nota\ncampo 01",
       "NotaCampo02":"Nota\ncampo 02"}
CATS=["C1","C2","C3","C4","C5"]
CATLAB={"C1":"C1 · Todo por los niños,\nsin los niños",
        "C2":"C2 · Escucha → aprendizaje\n/ desarrollo",
        "C3":"C3 · Lo importante para\nellos / para nosotros",
        "C4":"C4 · Identidad en disputa\n(infancia ↔ escuela)",
        "C5":"C5 · Participación: centro\n/ márgenes"}
COL={"C1":"#D1495B","C2":"#2E7D5B","C3":"#E09F3E","C4":"#3D6FB4","C5":"#8E5AA8"}

rows=[]
for f in sorted(glob.glob(os.path.join(DATADIR,"codificacion-*.csv"))):
    with open(f,newline='',encoding='utf-8') as fh:
        for d in csv.DictReader(fh): rows.append(d)
def cat_of(d):
    c=d["categoria_EPA"].strip(); return c.split()[0][:2] if c else "—"

M=np.zeros((len(CATS),len(ORDER)),dtype=int)
for d in rows:
    c=cat_of(d)
    if c in CATS: M[CATS.index(c), ORDER.index(d["fuente"])]+=1

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                     "axes.edgecolor":"#888888","figure.facecolor":"white","axes.facecolor":"white"})
fig=plt.figure(figsize=(15.5,7.4),dpi=200)
gs=fig.add_gridspec(1,2,width_ratios=[1.28,1.0],wspace=0.26,left=0.115,right=0.985,top=0.80,bottom=0.12)

# ----- PANEL A: heatmap frames x fuente -----
axA=fig.add_subplot(gs[0,0])
vmax=M.max()
im=axA.imshow(M,cmap="Blues",aspect="auto",vmin=0,vmax=vmax)
axA.set_xticks(range(len(ORDER))); axA.set_xticklabels([SHORT[s] for s in ORDER],fontsize=8.3)
axA.set_yticks(range(len(CATS))); axA.set_yticklabels([CATLAB[c] for c in CATS],fontsize=9)
for i in range(len(CATS)):
    axA.get_yticklabels()[i].set_color(COL[CATS[i]]); axA.get_yticklabels()[i].set_fontweight("bold")
for i in range(len(CATS)):
    for j in range(len(ORDER)):
        v=M[i,j]
        axA.text(j,i,str(v),ha="center",va="center",fontsize=9,
                 color="white" if v>vmax*0.55 else "#1b3a5f",fontweight="bold" if v>0 else "normal")
axA.set_xticks(np.arange(-.5,len(ORDER),1),minor=True)
axA.set_yticks(np.arange(-.5,len(CATS),1),minor=True)
axA.grid(which="minor",color="white",linewidth=2.2); axA.tick_params(which="minor",length=0)
axA.tick_params(axis="x",length=0); axA.tick_params(axis="y",length=0)
for sp in axA.spines.values(): sp.set_visible(False)
axA.set_title("a)  Tramos codificados por frame y fuente",loc="left",fontsize=11.5,fontweight="bold",pad=10,color="#1b3a5f")
cb=fig.colorbar(im,ax=axA,fraction=0.045,pad=0.02); cb.outline.set_visible(False)
cb.ax.tick_params(labelsize=8); cb.set_label("n.º de tramos",fontsize=8.5)

# ----- PANEL B: curvas de saturación acumulada -----
axB=fig.add_subplot(gs[0,1])
x=np.arange(len(ORDER))
cum=np.cumsum(M,axis=1)
for i,c in enumerate(CATS):
    y=cum[i]
    axB.plot(x,y,marker="o",markersize=5,linewidth=2.4,color=COL[c],label=c,zorder=3)
    final=y[-1]
    # punto donde alcanza >=90% del total final
    thr=0.9*final
    sat=next((k for k in range(len(y)) if y[k]>=thr), len(y)-1)
    axB.scatter([x[sat]],[y[sat]],s=130,facecolor="white",edgecolor=COL[c],linewidth=2.2,zorder=4)
    axB.text(x[-1]+0.12,final,f"{c} = {final}",va="center",fontsize=9,color=COL[c],fontweight="bold")
axB.set_xticks(x); axB.set_xticklabels([SHORT[s] for s in ORDER],fontsize=8.0)
axB.set_ylabel("Tramos acumulados por frame",fontsize=9.5)
axB.set_xlim(-0.3,len(ORDER)+0.9); axB.set_ylim(0,cum.max()*1.08)
axB.grid(axis="y",color="#E3E8EF",linewidth=1); axB.set_axisbelow(True)
for sp in ["top","right"]: axB.spines[sp].set_visible(False)
axB.spines["left"].set_color("#AAAAAA"); axB.spines["bottom"].set_color("#AAAAAA")
axB.set_title("b)  Saturación acumulada al incorporar cada fuente",loc="left",fontsize=11.5,fontweight="bold",pad=10,color="#1b3a5f")
axB.annotate("○  alcanza ≥ 90 % de su total",xy=(0.015,0.965),xycoords="axes fraction",
             fontsize=8,color="#555555",va="top")

fig.suptitle("Saturación de los cinco frames por participante × fuente",x=0.115,y=0.955,
             ha="left",fontsize=15.5,fontweight="bold",color="#14243a")
fig.text(0.115,0.885,"Proyecto «Escucha adulta» · 250 tramos codificados en 9 fuentes (Frame 1, code-to-code). "
         "El orden del eje refleja la incorporación de las fuentes al corpus.",
         ha="left",fontsize=9.5,color="#555555")
fig.savefig(OUT,dpi=200,bbox_inches="tight",facecolor="white")
print("Figura:",OUT)
print("Matriz:\n",M)
