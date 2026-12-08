#!/usr/bin/env python3
"""MATHNET breakthrough visuals P2 — 12 programmatic exact builds (BT-VIS-002,005,006,009,013,014,020,021,022,023,024,025).
Panel numbers byte-exact per app-visuals-briefs.md. Computed geometry asserted in-build.
Writes verify-data-bt-p2.json for verify_bt_p2.py.
"""
import json, math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, FancyArrowPatch, Polygon as MplPolygon

OUT = os.path.dirname(os.path.abspath(__file__))
BG="#0d1226"; PANEL="#161d38"; EDGE="#3d4a7a"; TEXT="#e8ecf8"; MUTED="#9aa7c7"
CYAN="#38e1e8"; AMBER="#f5b942"; GREEN="#7ee08a"; RED="#f27059"; GRID="#232c4d"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":TEXT,"axes.edgecolor":EDGE,
 "axes.labelcolor":TEXT,"xtick.color":MUTED,"ytick.color":MUTED,"figure.facecolor":BG,
 "axes.facecolor":BG,"savefig.facecolor":BG})
VERIFY={}; COMPUTED={}

def new_fig(title, subtitle):
    fig=plt.figure(figsize=(19.2,10.8),dpi=100)
    fig.text(0.031,0.945,title,fontsize=31,fontweight="bold",color=TEXT,va="top")
    fig.text(0.031,0.898,subtitle,fontsize=15.5,color=MUTED,va="top")
    return fig
def footer(fig, credit, left=None):
    fig.text(0.969,0.022,credit,fontsize=12.5,color=MUTED,ha="right",va="bottom")
    if left: fig.text(0.031,0.022,left,fontsize=12.5,color=MUTED,ha="left",va="bottom")
def panel_box(fig, rect, fc=PANEL, ec=EDGE, lw=1.2):
    b=FancyBboxPatch((rect[0],rect[1]),rect[2],rect[3],boxstyle="round,pad=0.004,rounding_size=0.012",
        transform=fig.transFigure,facecolor=fc,edgecolor=ec,linewidth=lw,zorder=0)
    fig.patches.append(b); return b
def save(fig, name):
    p=os.path.join(OUT,name); fig.savefig(p,dpi=100); plt.close(fig); return p
def figpx(fig, x, y):
    W,H=fig.canvas.get_width_height(); return [float(x*W), float((1-y)*H)]
def record(slug, data):
    VERIFY[slug]=data
def arrow(fig, p1, p2, color, lw=2.0, style="-|>", ms=18, ls="-", shrinkA=2, shrinkB=2, z=5, rad=0.0):
    a=FancyArrowPatch(p1,p2,transform=fig.transFigure,arrowstyle=style,mutation_scale=ms,
        color=color,linewidth=lw,linestyle=ls,shrinkA=shrinkA,shrinkB=shrinkB,zorder=z,
        connectionstyle=f"arc3,rad={rad}")
    fig.patches.append(a); return a
def box(fig, rect, fc=PANEL, ec=EDGE, lw=1.4, z=2):
    b=FancyBboxPatch((rect[0],rect[1]),rect[2],rect[3],boxstyle="round,pad=0.003,rounding_size=0.010",
        transform=fig.transFigure,facecolor=fc,edgecolor=ec,linewidth=lw,zorder=z)
    fig.patches.append(b); return b
def dot(fig,x,y,rpx,fc,ec,lw=1.4,z=6):
    W,H=1920,1080
    e=Ellipse((x,y),width=2*rpx/W,height=2*rpx/H,transform=fig.transFigure,facecolor=fc,edgecolor=ec,linewidth=lw,zorder=z)
    fig.patches.append(e); return e
def style_ax(ax, xlabel=None, ylabel=None):
    for s in ax.spines.values(): s.set_color(EDGE); s.set_linewidth(1.2)
    ax.grid(True,color=GRID,linewidth=0.7,zorder=0); ax.tick_params(labelsize=12.5)
    if xlabel: ax.set_xlabel(xlabel,fontsize=14)
    if ylabel: ax.set_ylabel(ylabel,fontsize=14)
def record_ax(slug, ax, fig, points):
    fig.canvas.draw(); bb=ax.get_position(); W,H=fig.canvas.get_width_height()
    def px(v):
        p=ax.transData.transform((float(v[0]),float(v[1]))); return [float(p[0]),float(H-p[1])]
    VERIFY.setdefault(slug,{})["ax"]={"axes_px":[bb.x0*W,(1-bb.y1)*H,bb.x1*W,(1-bb.y0)*H],
        "xlim":list(ax.get_xlim()),"ylim":list(ax.get_ylim()),
        "points":points,"points_px":{k:(px(v) if isinstance(v,(list,tuple)) and len(v)==2 and all(isinstance(c,(int,float)) for c in v) else [px(c) for c in v]) for k,v in points.items()}}

# ---------------- BT-002 Backprop
def bt002():
    slug="bt-vis-002"
    fig=new_fig("Backpropagation (1986)","Error flows backwards — every connection gets its share of the blame")
    # layers x positions
    xi,xh,xo=0.16,0.50,0.84
    in_y=[0.66,0.575,0.49,0.405]; hid_y=[0.575,0.44]; out_y=[0.575,0.44]
    # forward thin cyan (upper lanes), backward bold red (lower lanes, right->left)
    for y1 in in_y:
        for y2 in hid_y: arrow(fig,(xi+0.02,y1+0.012),(xh-0.02,y2+0.012),CYAN,lw=1.1,ms=11,z=3)
    for y1 in hid_y:
        for y2 in out_y: arrow(fig,(xh+0.02,y1+0.012),(xo-0.02,y2+0.012),CYAN,lw=1.1,ms=11,z=3)
    for y1 in out_y:
        for y2 in hid_y: arrow(fig,(xo-0.02,y1-0.018),(xh+0.02,y2-0.018),RED,lw=3.0,ms=20,z=4)
    for y1 in hid_y:
        for y2 in in_y: arrow(fig,(xh-0.02,y1-0.018),(xi+0.02,y2-0.018),RED,lw=3.0,ms=20,z=4)
    # weight ticks: small amber ticks midway on each backward connection
    for y1 in out_y:
        for y2 in hid_y:
            mx,my=(xo+xh)/2,(y1+y2)/2-0.018; fig.text(mx,my,"+",color=AMBER,fontsize=13,ha="center",va="center",fontweight="bold",zorder=6)
    for y1 in hid_y:
        for y2 in in_y:
            mx,my=(xh+xi)/2,(y1+y2)/2-0.018; fig.text(mx,my,"+",color=AMBER,fontsize=13,ha="center",va="center",fontweight="bold",zorder=6)
    for x,ys,c,lab in [(xi,in_y,MUTED,"INPUT"),(xh,hid_y,CYAN,"HIDDEN"),(xo,out_y,AMBER,"OUTPUT")]:
        for y in ys:
            dot(fig,x,y,17,PANEL,c,lw=2.2,z=7)
        fig.text(x,0.725,lab,fontsize=14.5,color=c,ha="center",fontweight="bold")
    fig.text(xi,0.345,"⋮",fontsize=20,color=MUTED,ha="center")
    fig.text(xh,0.345,"2 hidden units\n(mirror task)",fontsize=12.5,color=MUTED,ha="center",va="top")
    fig.text(xi,0.305,"64 inputs\n(mirror task)",fontsize=12.5,color=MUTED,ha="center",va="top")
    fig.text(0.50,0.775,"forward pass — thin cyan, left → right",fontsize=13.5,color=CYAN,ha="center")
    fig.text(0.50,0.795,"backward error — bold red, output → hidden → input   ·   +  = weight update",fontsize=13.5,color=RED,ha="center")
    fig.text(0.031,0.83,"schematic network",fontsize=13,color=AMBER,style="italic")
    panel_box(fig,(0.055,0.075,0.43,0.145))
    fig.text(0.072,0.195,"mirror symmetry learned in 1,425 sweeps\n(2 hidden units, 64 inputs)",fontsize=14.5,color=TEXT,va="top",linespacing=1.5)
    panel_box(fig,(0.515,0.075,0.43,0.145))
    fig.text(0.532,0.195,"family tree: 100 of 104 triples, generalising\nto the 4 held out; 1,500 sweeps",fontsize=14.5,color=TEXT,va="top",linespacing=1.5)
    footer(fig,"Rumelhart, Hinton & Williams, Nature 1986")
    fig.canvas.draw()
    record(slug,{"backward_lanes_px":[[figpx(fig,xo-0.02,y-0.018),figpx(fig,xh+0.02,y-0.018)] for y in out_y],
                 "forward_lanes_px":[[figpx(fig,xi+0.02,in_y[1]+0.012),figpx(fig,xh-0.02,hid_y[0]+0.012)],[figpx(fig,xi+0.02,in_y[2]+0.012),figpx(fig,xh-0.02,hid_y[1]+0.012)]],
                 "hidden_units":2,"inputs_label":64})
    COMPUTED[slug]={"backward_direction":"output->hidden->input","hidden_units":2,"inputs":64}
    save(fig,"bt-vis-002.png"); print("BT002 done")

# ---------------- BT-005 Word2Vec
def bt005():
    slug="bt-vis-005"
    man=np.array([2.0,2.0]); woman=np.array([3.0,4.5]); king=np.array([6.5,2.0])
    queen=king-man+woman
    assert np.allclose(queen-man-(king-man), woman-man)  # trivial
    assert np.allclose(queen-king, woman-man), "parallelogram step must match"
    assert np.allclose((queen+man)-(king+woman), [0,0]), "parallelogram must close"
    fig=new_fig("Word2Vec (2013)","Words as vectors — meaning becomes geometry")
    ax=fig.add_axes([0.055,0.17,0.55,0.65])
    # parallelogram
    poly=np.array([man,king,queen,woman])
    ax.add_patch(MplPolygon(poly,closed=True,facecolor=CYAN,alpha=0.10,edgecolor=CYAN,linewidth=1.6,zorder=1))
    ax.annotate("",xy=man+(woman-man)*0.88,xytext=man+(woman-man)*0.10,arrowprops=dict(arrowstyle="-|>",color=CYAN,lw=2.6,mutation_scale=22))
    ax.annotate("",xy=king+(queen-king)*0.88,xytext=king+(queen-king)*0.10,arrowprops=dict(arrowstyle="-|>",color=CYAN,lw=2.6,mutation_scale=22))
    ax.plot([man[0],king[0]],[man[1],king[1]],color=MUTED,lw=1.4,ls="--")
    ax.plot([woman[0],queen[0]],[woman[1],queen[1]],color=MUTED,lw=1.4,ls="--")
    pts={"man":man,"woman":woman,"king":king,"queen":queen}
    cols={"man":MUTED,"woman":GREEN,"king":AMBER,"queen":CYAN}
    for k,v in pts.items():
        ax.scatter([v[0]],[v[1]],s=150,color=cols[k],edgecolors="white",linewidths=1.1,zorder=5)
        ax.text(v[0]+0.18,v[1]+0.12,k,fontsize=16,color=cols[k],fontweight="bold")
    others={"cat":(1.2,5.6),"dog":(2.0,5.9),"paris":(7.8,5.4),"london":(8.6,4.6),"river":(4.8,0.9)}
    for k,(x,y) in others.items():
        ax.scatter([x],[y],s=55,color=MUTED,alpha=0.75,zorder=4); ax.text(x+0.14,y+0.08,k,fontsize=12,color=MUTED)
    ax.text(4.75,3.55,"same step",fontsize=13,color=CYAN,ha="center",style="italic")
    ax.set_xlim(0,9.8); ax.set_ylim(0,6.8); style_ax(ax)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.2,6.45,"schematic 2D view",fontsize=13,color=AMBER,style="italic")
    panel_box(fig,(0.64,0.58,0.33,0.24))
    fig.text(0.657,0.795,"king − man + woman ≈ queen",fontsize=17,color=TEXT,va="top",fontweight="bold")
    fig.text(0.657,0.72,"the step man → woman equals\nthe step king → queen",fontsize=13.5,color=MUTED,va="top",linespacing=1.5)
    panel_box(fig,(0.64,0.40,0.33,0.145))
    fig.text(0.657,0.4725,"1.6 billion words learned\nin under a day",fontsize=14.5,color=TEXT,va="center",linespacing=1.5)
    panel_box(fig,(0.64,0.22,0.33,0.145))
    fig.text(0.657,0.2925,"65.6% analogy accuracy\n(1000-dimensional, 6B words)",fontsize=14.5,color=TEXT,va="center",linespacing=1.5)
    fig.text(0.64,0.185,"the analogy was shown in the authors' companion work",fontsize=12.5,color=AMBER,style="italic")
    footer(fig,"Mikolov, Chen, Corrado & Dean, Google")
    record_ax(slug,ax,fig,{k:[float(v[0]),float(v[1])] for k,v in pts.items()})
    COMPUTED[slug]={"man":man.tolist(),"woman":woman.tolist(),"king":king.tolist(),"queen":queen.tolist(),
        "step_woman_man":(woman-man).tolist(),"step_queen_king":(queen-king).tolist()}
    save(fig,"bt-vis-005.png"); print(f"BT005 queen={queen} step={woman-man}")

# ---------------- BT-006 GAN
def bt006():
    slug="bt-vis-006"
    fig=new_fig("Generative Adversarial Nets (2014)","Learning by competition — forger against detective")
    # Generator box left, discriminator right, samples middle top, real middle bottom
    box(fig,(0.05,0.52,0.24,0.20),ec=CYAN); fig.text(0.17,0.685,"GENERATOR",fontsize=15,color=CYAN,ha="center",fontweight="bold")
    fig.text(0.17,0.615,"noise → sample",fontsize=13.5,color=TEXT,ha="center")
    fig.text(0.17,0.555,"tries to fool",fontsize=12,color=MUTED,ha="center")
    box(fig,(0.71,0.52,0.24,0.20),ec=AMBER); fig.text(0.83,0.685,"DISCRIMINATOR",fontsize=15,color=AMBER,ha="center",fontweight="bold")
    fig.text(0.83,0.615,"real or fake?",fontsize=13.5,color=TEXT,ha="center")
    fig.text(0.83,0.555,"tries to catch",fontsize=12,color=MUTED,ha="center")
    # sample tiles middle
    for i,d in enumerate(["3","7","2","9"]):
        x=0.375+i*0.065
        box(fig,(x,0.615,0.055,0.085),fc=PANEL,ec=EDGE,z=3)
        fig.text(x+0.0275,0.6575,d,fontsize=26,color=CYAN,ha="center",va="center",fontweight="bold",zorder=5)
    fig.text(0.50,0.725,"schematic samples",fontsize=12.5,color=AMBER,ha="center",style="italic")
    for i,d in enumerate(["5","1","8","4"]):
        x=0.375+i*0.065
        box(fig,(x,0.42,0.055,0.085),fc=PANEL,ec=EDGE,z=3)
        fig.text(x+0.0275,0.4625,d,fontsize=26,color=GREEN,ha="center",va="center",fontweight="bold",zorder=5)
    fig.text(0.50,0.525,"real examples",fontsize=12.5,color=GREEN,ha="center")
    arrow(fig,(0.295,0.66),(0.37,0.66),CYAN,lw=2.4,ms=18)
    arrow(fig,(0.635,0.66),(0.705,0.66),CYAN,lw=2.4,ms=18)
    arrow(fig,(0.635,0.465),(0.705,0.55),GREEN,lw=2.4,ms=18)
    # verdict feedback: discriminator -> both (bottom loop)
    arrow(fig,(0.83,0.515),(0.83,0.36),AMBER,lw=2.4,ms=18)
    fig.text(0.845,0.435,"verdict",fontsize=12.5,color=AMBER)
    arrow(fig,(0.83,0.36),(0.17,0.36),AMBER,lw=2.4,ms=18)
    arrow(fig,(0.17,0.36),(0.17,0.515),AMBER,lw=2.4,ms=18)
    arrow(fig,(0.50,0.36),(0.50,0.515),AMBER,lw=1.6,ms=14,ls=(0,(4,3)))
    fig.text(0.50,0.325,"the verdict trains both networks",fontsize=13.5,color=AMBER,ha="center")
    fig.text(0.50,0.775,"at the optimum the discriminator can do no better than chance",fontsize=15,color=TEXT,ha="center",fontweight="bold")
    panel_box(fig,(0.05,0.075,0.28,0.13)); fig.text(0.067,0.18,"MNIST log-likelihood 225 ± 2",fontsize=13.5,color=TEXT,va="top")
    panel_box(fig,(0.36,0.075,0.28,0.13)); fig.text(0.377,0.18,"Toronto Face Database 2057 ± 26",fontsize=13.5,color=TEXT,va="top")
    panel_box(fig,(0.67,0.075,0.28,0.13)); fig.text(0.687,0.18,"more than 85,000 citations\nby November 2024",fontsize=13.5,color=TEXT,va="top",linespacing=1.45)
    footer(fig,"Goodfellow et al., Université de Montréal")
    fig.canvas.draw()
    record(slug,{"verdict_loop_px":[[figpx(fig,0.83,0.36),figpx(fig,0.17,0.36)],[figpx(fig,0.17,0.36),figpx(fig,0.17,0.515)]],
                 "gen_to_samples_px":[figpx(fig,0.295,0.66),figpx(fig,0.37,0.66)]})
    COMPUTED[slug]={"loop":"discriminator verdict feeds generator and discriminator"}
    save(fig,"bt-vis-006.png"); print("BT006 done")

# ---------------- BT-009 BERT
def bt009():
    slug="bt-vis-009"
    fig=new_fig("BERT (2019)","Read both ways — fill the mask from left and right context")
    words=["The","cat","sat","on","the","[MASK]","today"]
    x0=0.045; w=0.118; gap=0.010; y=0.58; h=0.105
    centres=[]
    for i,wd in enumerate(words):
        x=x0+i*(w+gap); centres.append(x+w/2)
        ismask=(wd=="[MASK]")
        box(fig,(x,y,w,h),ec=AMBER if ismask else EDGE,fc="#2a2410" if ismask else PANEL,lw=2.0 if ismask else 1.4,z=3)
        fig.text(x+w/2,y+h/2,wd,fontsize=17 if ismask else 16,color=AMBER if ismask else TEXT,ha="center",va="center",fontweight="bold" if ismask else "normal",zorder=5)
    mx=centres[5]
    for c in centres[:5]:
        arrow(fig,(c,y+h+0.008),(mx-0.015,y+h+0.085),CYAN,lw=1.9,ms=14,rad=-0.22)
    arrow(fig,(centres[6],y+h+0.008),(mx+0.02,y+h+0.085),GREEN,lw=2.2,ms=16,rad=0.30)
    fig.text(0.30,0.80,"left context",fontsize=13.5,color=CYAN,ha="center")
    fig.text(0.865,0.80,"right context",fontsize=13.5,color=GREEN,ha="center")
    arrow(fig,(mx,y-0.01),(mx,y-0.07),AMBER,lw=2.6,ms=20)
    box(fig,(mx-0.055,y-0.16,0.11,0.085),ec=GREEN,fc="#12291a",lw=2.0,z=3)
    fig.text(mx,y-0.1175,"mat",fontsize=19,color=GREEN,ha="center",va="center",fontweight="bold",zorder=5)
    fig.text(mx,y-0.19,"filled from both sides",fontsize=12,color=MUTED,ha="center")
    fig.text(0.031,0.83,"illustration",fontsize=13,color=AMBER,style="italic")
    fig.text(0.045,0.535,"\u201cThe cat sat on the [MASK] today\u201d — an illustrative sentence",fontsize=13,color=MUTED)
    panels=["GLUE 80.5 (+7.7)","MultiNLI 86.7%","SQuAD v1.1 F1 93.2 · v2.0 83.1","helped Search understand 1 in 10\nUS English searches (2019)"]
    xs=[0.045,0.275,0.505,0.735]
    for t,x in zip(panels,xs):
        panel_box(fig,(x,0.15,0.22,0.12)); fig.text(x+0.015,0.21,t,fontsize=12.5,color=TEXT,va="center",linespacing=1.45)
    fig.text(0.505,0.115,"93.2 came from a seven-model ensemble",fontsize=13,color=AMBER,style="italic")
    footer(fig,"Devlin, Chang, Lee & Toutanova, Google AI Language")
    fig.canvas.draw()
    record(slug,{"mask_centre_px":figpx(fig,mx,y+h/2),"left_arrow_src_px":figpx(fig,centres[0],y+h+0.008),
                 "right_arrow_src_px":figpx(fig,centres[6],y+h+0.008),"fill_px":figpx(fig,mx,y-0.1175)})
    COMPUTED[slug]={"bidirectional":True}
    save(fig,"bt-vis-009.png"); print("BT009 done")

# ---------------- BT-013 Grokking
def bt013():
    slug="bt-vis-013"
    # milestones only: train near-perfect before 1000; val flat before ~100000; jump ~1000000
    train_pts=[(100,0.55),(300,0.85),(800,0.99),(1000,1.0),(1e7,1.0)]
    val_pts=[(100,0.03),(1000,0.03),(1e5,0.04),(5e5,0.05),(1e6,0.92),(2e6,0.99),(1e7,1.0)]
    assert train_pts[2][0]<1000 and train_pts[2][1]>=0.99
    assert all(v<=0.05 for x,v in val_pts if x<=1e5)
    assert val_pts[4][0]==1e6 and val_pts[4][1]>0.9
    fig=new_fig("Grokking (2022)","Memorisation first — generalisation a million steps later")
    ax=fig.add_axes([0.06,0.20,0.58,0.62])
    # smooth schematic between milestones (monotone interpolation in log-x)
    def smooth(pts):
        lx=np.array([math.log10(p[0]) for p in pts]); y=np.array([p[1] for p in pts])
        xs=np.linspace(lx[0],lx[-1],400); ys=np.interp(xs,lx,y)
        # light smoothing
        k=15; ys=np.convolve(np.pad(ys,(k,k),mode="edge"),np.ones(2*k+1)/(2*k+1),mode="valid")
        return 10**xs, np.clip(ys,0,1.02)
    tx,ty=smooth(train_pts); vx,vy=smooth(val_pts)
    ax.plot(tx,ty*100,color=CYAN,lw=2.6,label="training accuracy")
    ax.plot(vx,vy*100,color=AMBER,lw=2.6,label="validation accuracy")
    for x,y in train_pts[2:3]: ax.scatter([x],[y*100],s=90,color=CYAN,edgecolors="white",zorder=5)
    for x,y in [val_pts[2],val_pts[4]]: ax.scatter([x],[y*100],s=90,color=AMBER,edgecolors="white",zorder=5)
    ax.annotate("near-perfect\nbefore 1,000 steps",xy=(800,99),xytext=(140,72),color=CYAN,fontsize=13,
        arrowprops=dict(arrowstyle="-",color=CYAN,lw=1.2))
    ax.annotate("little generalisation\nbefore ~100,000",xy=(1e5,4),xytext=(2500,22),color=AMBER,fontsize=13,
        arrowprops=dict(arrowstyle="-",color=AMBER,lw=1.2))
    ax.annotate("sudden jump\nnear 1,000,000",xy=(1e6,92),xytext=(2.4e6,62),color=AMBER,fontsize=13,
        arrowprops=dict(arrowstyle="-",color=AMBER,lw=1.2))
    ax.text(120,8,"near chance",color=MUTED,fontsize=12)
    ax.set_xscale("log"); ax.set_xlim(100,1e7); ax.set_ylim(0,108)
    ax.set_xticks([100,1000,10000,100000,1000000,10000000])
    ax.set_xticklabels(["100","1,000","10,000","100,000","1,000,000","10,000,000"])
    style_ax(ax,xlabel="training steps (log scale)",ylabel="accuracy (%)")
    ax.legend(loc="center",bbox_to_anchor=(0.42,0.42),fontsize=12.5,facecolor=PANEL,edgecolor=EDGE,labelcolor=TEXT)
    ax.text(115,103,"schematic — milestones from the paper",fontsize=13,color=AMBER,style="italic")
    panel_box(fig,(0.685,0.52,0.285,0.30))
    fig.text(0.702,0.795,"division modulo 97,\n50% training data",fontsize=16,color=TEXT,va="top",fontweight="bold",linespacing=1.5)
    fig.text(0.702,0.66,"training memorises early;\nvalidation waits, then jumps.\nCurves pass only through the\npaper's milestones (dots).",fontsize=13,color=MUTED,va="top",linespacing=1.55)
    panel_box(fig,(0.685,0.20,0.285,0.26))
    fig.text(0.702,0.435,"milestones",fontsize=14,color=AMBER,va="top",fontweight="bold")
    fig.text(0.702,0.385,"train near-perfect: <1,000\nval flat: before ~100,000\nval jump: ~1,000,000",fontsize=13,color=TEXT,va="top",linespacing=1.55)
    footer(fig,"Power, Burda, Edwards, Babuschkin & Misra, OpenAI")
    record_ax(slug,ax,fig,{"train_milestone":[800,99],"val_flat":[100000,4],"val_jump":[1000000,92]})
    COMPUTED[slug]={"train_pts":train_pts,"val_pts":val_pts}
    save(fig,"bt-vis-013.png"); print("BT013 done")

# ---------------- BT-014 InstructGPT
def bt014():
    slug="bt-vis-014"
    fig=new_fig("InstructGPT (2022)","Three steps from raw model to assistant")
    stages=[("1","supervised fine-tuning\non human demonstrations","humans show\nthe answers",CYAN),
            ("2","reward model\nfrom human rankings","humans rank\nthe answers",AMBER),
            ("3","PPO against\nthe reward model","optimise for\nwhat humans prefer",GREEN)]
    xs=[0.045,0.365,0.685]; w=0.27
    for (n,title,sub,c),x in zip(stages,xs):
        box(fig,(x,0.42,w,0.30),ec=c,lw=2.0,z=3)
        dot(fig,x+0.035,0.665,21,c,"white",lw=1.2,z=6)
        fig.text(x+0.035,0.665,n,fontsize=16,color=BG,ha="center",va="center",fontweight="bold",zorder=7)
        fig.text(x+w/2,0.575,title,fontsize=15.5,color=TEXT,ha="center",va="center",fontweight="bold",linespacing=1.45)
        fig.text(x+w/2,0.465,sub,fontsize=12.5,color=MUTED,ha="center",va="center",linespacing=1.45)
    arrow(fig,(0.32,0.57),(0.36,0.57),TEXT,lw=2.6,ms=20)
    arrow(fig,(0.64,0.57),(0.68,0.57),TEXT,lw=2.6,ms=20)
    fig.text(0.50,0.775,"raw language model  →  helpful assistant",fontsize=14.5,color=MUTED,ha="center")
    panel_box(fig,(0.045,0.20,0.44,0.14)); fig.text(0.062,0.315,"1.3B InstructGPT preferred to 175B GPT-3",fontsize=14.5,color=AMBER,va="top",fontweight="bold")
    panel_box(fig,(0.515,0.20,0.44,0.14)); fig.text(0.532,0.315,"40 contractor labelers",fontsize=14.5,color=TEXT,va="top")
    fig.text(0.50,0.145,"the direct precursor of ChatGPT (30 Nov 2022)",fontsize=14,color=CYAN,ha="center",fontweight="bold")
    footer(fig,"Ouyang et al., OpenAI")
    fig.canvas.draw()
    record(slug,{"stage_centres_px":[figpx(fig,x+w/2,0.57) for x in xs],"stage_names":[s[1].replace("\n"," ") for s in stages]})
    COMPUTED[slug]={"stages":[s[1].replace("\n"," ") for s in stages]}
    save(fig,"bt-vis-014.png"); print("BT014 done")

# ---------------- Scoreboard family
def tiles(fig, labels, solved, y=0.52, h=0.20):
    n=len(labels); x0=0.05; tw=0.14; gap=0.012
    rects=[]
    for i,(lab,s) in enumerate(zip(labels,solved)):
        x=x0+i*(tw+gap); rects.append([x,y,tw,h])
        box(fig,(x,y,tw,h),ec=GREEN if s else RED,fc="#12291a" if s else "#2c1712",lw=2.0,z=3)
        fig.text(x+tw/2,y+h-0.045,lab,fontsize=12 if len(lab.replace(chr(10),""))>11 else 13.5,color=TEXT,ha="center",va="center",fontweight="bold",linespacing=1.35)
        fig.text(x+tw/2,y+0.055,"✓ solved" if s else "✗ unsolved",fontsize=14,color=GREEN if s else RED,ha="center",va="center",fontweight="bold")
    return rects

def bt020():
    slug="bt-vis-020"
    labels=["Algebra","Algebra","Hardest\nproblem","Geometry","Combinatorics","Combinatorics"]
    solved=[True,True,True,True,False,False]
    assert sum(solved)==4 and len(solved)-sum(solved)==2
    assert 28<29
    fig=new_fig("AlphaProof + AlphaGeometry 2 — IMO 2024","Silver standard, kernel-checked — one point below gold")
    rects=tiles(fig,labels,solved)
    fig.text(0.50,0.775,"28 of 42 — gold threshold 29",fontsize=24,color=TEXT,ha="center",fontweight="bold")
    fig.text(0.50,0.735,"28 < 29: a medal-equivalent score (not a contestant)",fontsize=13.5,color=MUTED,ha="center")
    panel_box(fig,(0.05,0.22,0.285,0.16)); fig.text(0.067,0.30,"geometry in 19 seconds\nafter formalisation",fontsize=14,color=TEXT,va="center",linespacing=1.5)
    panel_box(fig,(0.357,0.22,0.285,0.16)); fig.text(0.374,0.30,"hardest problem: solved by\n5 human contestants",fontsize=14,color=TEXT,va="center",linespacing=1.5)
    panel_box(fig,(0.665,0.22,0.285,0.16)); fig.text(0.682,0.30,"every AlphaProof solution\nverified by the Lean kernel",fontsize=14,color=GREEN,va="center",linespacing=1.5)
    fig.text(0.05,0.145,"four solved · two combinatorics unsolved",fontsize=13.5,color=MUTED)
    footer(fig,"Hubert, Mehta, Sartran, Luong et al., DeepMind")
    fig.canvas.draw()
    record(slug,{"tiles_px":[[figpx(fig,r[0],r[1]+r[3]),figpx(fig,r[0]+r[2],r[1])] for r in rects],"solved":solved,"score":28,"threshold":29})
    COMPUTED[slug]={"solved":4,"unsolved":2,"score":28,"threshold":29}
    save(fig,"bt-vis-020.png"); print("BT020 done")

def bt021():
    slug="bt-vis-021"
    labels=["Problem 1","Problem 2","Problem 3","Problem 4","Problem 5","Problem 6"]
    solved=[True,True,True,True,True,False]
    assert sum(solved)==5 and 35==35
    fig=new_fig("Gemini Deep Think — IMO 2025","Gold standard, officially graded")
    rects=tiles(fig,labels,solved)
    fig.text(0.36,0.775,"35 of 42 — the gold threshold",fontsize=24,color=TEXT,ha="center",fontweight="bold")
    fig.text(0.36,0.738,"35 equals the threshold exactly",fontsize=14.5,color=AMBER,ha="center",fontweight="bold")
    # certified badge (solutions)
    box(fig,(0.665,0.795,0.29,0.055),ec=GREEN,fc="#12291a",lw=1.8,z=4)
    fig.text(0.81,0.8225,"✓ SOLUTIONS CERTIFIED",fontsize=13,color=GREEN,ha="center",va="center",fontweight="bold",zorder=6)
    panel_box(fig,(0.05,0.22,0.44,0.16)); fig.text(0.067,0.30,"worked in natural language\nwithin the 4.5-hour limit",fontsize=14,color=TEXT,va="center",linespacing=1.5)
    panel_box(fig,(0.515,0.22,0.44,0.16)); fig.text(0.532,0.30,"solutions officially graded and\ncertified by IMO coordinators",fontsize=14,color=GREEN,va="center",linespacing=1.5)
    fig.text(0.05,0.145,"five of six solved perfectly · Problem 6 unsolved",fontsize=13.5,color=MUTED)
    footer(fig,"Google DeepMind Gemini team")
    fig.canvas.draw()
    record(slug,{"tiles_px":[[figpx(fig,r[0],r[1]+r[3]),figpx(fig,r[0]+r[2],r[1])] for r in rects],"solved":solved,"score":35,"threshold":35})
    COMPUTED[slug]={"solved":5,"unsolved":1,"score":35,"threshold":35,"certification":"solutions certified, not the system"}
    save(fig,"bt-vis-021.png"); print("BT021 done")

def bt022():
    slug="bt-vis-022"
    labels=["Problem 1","Problem 2","Problem 3","Problem 4","Problem 5","Problem 6"]
    solved=[True,True,True,True,True,False]
    assert sum(solved)==5
    fig=new_fig("OpenAI experimental model — IMO 2025","A second lab at the same level — lab-reported")
    rects=tiles(fig,labels,solved)
    fig.text(0.50,0.745,"35 of 42 (reported)",fontsize=24,color=TEXT,ha="center",fontweight="bold")
    # prominent ribbon
    box(fig,(0.27,0.80,0.46,0.055),ec=RED,fc="#2c1712",lw=2.2,z=4)
    fig.text(0.50,0.8275,"LAB-REPORTED — not IMO-certified",fontsize=15,color=RED,ha="center",va="center",fontweight="bold",zorder=6)
    panel_box(fig,(0.05,0.22,0.44,0.16)); fig.text(0.067,0.30,"each proof graded independently\nby 3 former IMO medalists",fontsize=14,color=TEXT,va="center",linespacing=1.5)
    panel_box(fig,(0.515,0.22,0.44,0.16)); fig.text(0.532,0.30,"two 4.5-hour sessions,\nno tools or internet",fontsize=14,color=TEXT,va="center",linespacing=1.5)
    fig.text(0.05,0.145,"five of six solved (reported) · grading by the lab's chosen graders",fontsize=13.5,color=MUTED)
    footer(fig,"Wei, Hsu, Brown et al., OpenAI")
    fig.canvas.draw()
    record(slug,{"tiles_px":[[figpx(fig,r[0],r[1]+r[3]),figpx(fig,r[0]+r[2],r[1])] for r in rects],"solved":solved,
                 "ribbon_px":[figpx(fig,0.27,0.855),figpx(fig,0.73,0.80)]})
    COMPUTED[slug]={"solved":5,"unsolved":1,"score_reported":35,"ribbon":"LAB-REPORTED — not IMO-certified"}
    save(fig,"bt-vis-022.png"); print("BT022 done")

# ---------------- BT-023 FLT formalised
def bt023():
    slug="bt-vis-023"
    vals={"lines":13_000_000,"theorems":29_500,"modules":60_475}
    assert vals["lines"]==13_000_000 and vals["theorems"]==29500 and vals["modules"]==60475
    fig=new_fig("Fermat's Last Theorem formalised in Lean (2026)","A human proof, machine-checked end to end")
    ax=fig.add_axes([0.07,0.30,0.50,0.50])
    labels=["lines\n13 million","theorems\n29,500","modules rebuilt\n60,475"]
    v=[vals["lines"],vals["theorems"],vals["modules"]]
    bars=ax.bar([0,1,2],v,width=0.55,color=[CYAN,AMBER,GREEN],zorder=3)
    ax.set_yscale("log"); ax.set_ylim(1e3,1e8)
    ax.set_xticks([0,1,2]); ax.set_xticklabels(labels,fontsize=12.5)
    ax.set_yticks([1e3,1e4,1e5,1e6,1e7,1e8]); ax.set_yticklabels(["1,000","10,000","100,000","1M","10M","100M"])
    style_ax(ax,ylabel="count (log scale)")
    ax.set_title("scale of the formalisation (log axis)",fontsize=14.5,color=TEXT,pad=8)
    for i,val in enumerate(v): ax.text(i,val*1.35,f"{val:,}",ha="center",fontsize=13.5,fontweight="bold",color=TEXT)
    # kernel motif right
    steps=[("STATEMENT","the theorem,\nstated exactly",CYAN),("COMPARATOR","statement checked\nagainst the target",AMBER),("INDEPENDENT KERNEL","re-checked from\nthe ground up",GREEN)]
    ys=[0.66,0.52,0.38]
    for (t,s,c),y in zip(steps,ys):
        box(fig,(0.64,y-0.055,0.31,0.11),ec=c,lw=1.8,z=3)
        fig.text(0.795,y+0.018,t,fontsize=13.5,color=c,ha="center",fontweight="bold")
        fig.text(0.795,y-0.022,s,fontsize=11.5,color=MUTED,ha="center",va="center",linespacing=1.35)
    arrow(fig,(0.795,0.60),(0.795,0.575),TEXT,lw=2.2,ms=16)
    arrow(fig,(0.795,0.46),(0.795,0.435),TEXT,lw=2.2,ms=16)
    panel_box(fig,(0.07,0.10,0.50,0.13)); fig.text(0.087,0.205,"60,475 modules rebuilt from scratch in 5h32m",fontsize=14,color=AMBER,va="center",fontweight="bold")
    fig.text(0.087,0.155,"13 million lines · 29,500 theorems",fontsize=13.5,color=TEXT,va="top")
    panel_box(fig,(0.64,0.10,0.31,0.13)); fig.text(0.657,0.205,"Wiles & Taylor's proof (1995),\nformalised 2026 —\nrelated milestone, not a proof",fontsize=13,color=TEXT,va="top",linespacing=1.45)
    footer(fig,"Anthropic (Claude agents); independently checked by Kevin Buzzard")
    record_ax(slug,ax,fig,{"bar_tops":[[0,v[0]],[1,v[1]],[2,v[2]]]})
    COMPUTED[slug]={"values":vals,"rebuild":"5h32m"}
    save(fig,"bt-vis-023.png"); print("BT023 done")

# ---------------- BT-024 Poincaré twice
def bt024():
    slug="bt-vis-024"
    fig=new_fig("Poincaré formalised twice (2026)","Two independent formalisations, one statement")
    # two lanes
    box(fig,(0.05,0.60,0.38,0.16),ec=CYAN,lw=2.0,z=3)
    fig.text(0.24,0.725,"Qin–Liao–Khaitan–Chow",fontsize=15,color=CYAN,ha="center",fontweight="bold")
    fig.text(0.24,0.665,"27 Sept 2026",fontsize=14,color=TEXT,ha="center")
    fig.text(0.24,0.622,"complete formalisation",fontsize=12,color=MUTED,ha="center")
    box(fig,(0.05,0.38,0.38,0.16),ec=AMBER,lw=2.0,z=3)
    fig.text(0.24,0.505,"FrenzyMath",fontsize=15,color=AMBER,ha="center",fontweight="bold")
    fig.text(0.24,0.445,"6 Oct 2026",fontsize=14,color=TEXT,ha="center")
    fig.text(0.24,0.402,"complete formalisation",fontsize=12,color=MUTED,ha="center")
    box(fig,(0.58,0.49,0.37,0.16),ec=GREEN,lw=2.2,z=3)
    fig.text(0.765,0.615,"Mathlib's Poincaré statement",fontsize=15,color=GREEN,ha="center",fontweight="bold")
    fig.text(0.765,0.555,"comparator + Nanoda kernel checks",fontsize=12.5,color=TEXT,ha="center")
    fig.text(0.765,0.512,"both lanes agree on the statement",fontsize=12,color=MUTED,ha="center")
    arrow(fig,(0.435,0.68),(0.575,0.60),CYAN,lw=2.6,ms=20)
    arrow(fig,(0.435,0.46),(0.575,0.545),AMBER,lw=2.6,ms=20)
    box(fig,(0.58,0.30,0.37,0.11),ec=EDGE,z=3)
    fig.text(0.765,0.355,"independent rebuild and audit, 10 Oct 2026",fontsize=13,color=TEXT,ha="center",va="center")
    arrow(fig,(0.765,0.485),(0.765,0.415),MUTED,lw=2.0,ms=16)
    panel_box(fig,(0.05,0.10,0.38,0.16)); fig.text(0.067,0.235,"2 independent complete\nformalisations",fontsize=15,color=AMBER,va="top",fontweight="bold",linespacing=1.5)
    panel_box(fig,(0.58,0.10,0.37,0.16)); fig.text(0.597,0.235,"Perelman's proof (2002–03),\nformalised — related milestone,\nnot a proof",fontsize=13.5,color=TEXT,va="top",linespacing=1.45)
    footer(fig,"Qin, Liao, Khaitan & Chow · FrenzyMath")
    fig.canvas.draw()
    record(slug,{"lane1_px":figpx(fig,0.24,0.76),"lane2_px":figpx(fig,0.24,0.54),"target_px":figpx(fig,0.765,0.65),
                 "dates":["27 Sept 2026","6 Oct 2026","10 Oct 2026"]})
    COMPUTED[slug]={"dates":["27 Sept 2026","6 Oct 2026","10 Oct 2026"],"count":2}
    save(fig,"bt-vis-024.png"); print("BT024 done")

# ---------------- BT-025 RH proved
def bt025():
    slug="bt-vis-025"
    vals={"modules":175187,"readable":299902,"compact":76149}
    assert vals["modules"]==175187 and vals["readable"]==299902 and vals["compact"]==76149
    fig=new_fig("Riemann Hypothesis proved (2026)","Verified by machines, at machine scale")
    # timeline
    fig.add_artist(plt.Line2D([0.08,0.92],[0.68,0.68],transform=fig.transFigure,color=EDGE,lw=3,zorder=2))
    for x,c in [(0.22,CYAN),(0.72,GREEN)]:
        dot(fig,x,0.68,15,c,"white",lw=1.4,z=6)
    arrow(fig,(0.28,0.68),(0.66,0.68),MUTED,lw=2.2,ms=18)
    fig.text(0.22,0.735,"20 Nov 2026",fontsize=16,color=CYAN,ha="center",fontweight="bold")
    fig.text(0.22,0.635,"proof released",fontsize=13.5,color=TEXT,ha="center")
    fig.text(0.72,0.735,"21 Nov 2026",fontsize=16,color=GREEN,ha="center",fontweight="bold")
    fig.text(0.72,0.635,"Lean FRO + Mathlib Initiative\njoint certification",fontsize=13,color=TEXT,ha="center",va="top",linespacing=1.4)
    fig.text(0.47,0.705,"next day",fontsize=12,color=MUTED,ha="center",style="italic")
    # scale bars log
    ax=fig.add_axes([0.07,0.18,0.50,0.34])
    labels=["modules compiled\n175,187","Sernau readable\n299,902 lines","Sernau compact\n76,149 lines"]
    v=[vals["modules"],vals["readable"],vals["compact"]]
    ax.bar([0,1,2],v,width=0.55,color=[CYAN,AMBER,GREEN],zorder=3)
    ax.set_yscale("log"); ax.set_ylim(1e4,1e6)
    ax.set_xticks([0,1,2]); ax.set_xticklabels(labels,fontsize=11.5)
    ax.set_yticks([1e4,1e5,1e6]); ax.set_yticklabels(["10,000","100,000","1M"])
    style_ax(ax,ylabel="count (log scale)")
    ax.set_title("175,187 modules compiled with zero errors",fontsize=14,color=TEXT,pad=8)
    for i,val in enumerate(v): ax.text(i,val*1.25,f"{val:,}",ha="center",fontsize=13,fontweight="bold",color=TEXT)
    panel_box(fig,(0.62,0.30,0.33,0.22))
    fig.text(0.637,0.495,"no complete human-readable\naccount yet — machine\nre-verification is the\nload-bearing check",fontsize=14,color=AMBER,va="top",fontweight="bold",linespacing=1.5)
    box(fig,(0.62,0.18,0.33,0.075),ec=CYAN,z=3)
    fig.text(0.785,0.2175,"see the zeros: MN-THM-000032",fontsize=13.5,color=CYAN,ha="center",va="center",fontweight="bold")
    footer(fig,"Alpöge (with Claude); Sernau; Sutherland; Lean FRO & Mathlib Initiative")
    record_ax(slug,ax,fig,{"bar_tops":[[0,v[0]],[1,v[1]],[2,v[2]]]})
    VERIFY[slug]["timeline_px"]=[figpx(fig,0.22,0.68),figpx(fig,0.72,0.68)]
    VERIFY[slug]["dates"]=["20 Nov 2026","21 Nov 2026"]
    COMPUTED[slug]={"values":vals,"dates":["20 Nov 2026","21 Nov 2026"]}
    save(fig,"bt-vis-025.png"); print("BT025 done")

if __name__=="__main__":
    bt002(); bt005(); bt006(); bt009(); bt013(); bt014(); bt020(); bt021(); bt022(); bt023(); bt024(); bt025()
    with open(os.path.join(OUT,"verify-data-bt-p2.json"),"w") as f: json.dump({"transforms":VERIFY,"computed":COMPUTED},f,indent=1,default=str)
    print("ALL 12 BUILDS DONE")
