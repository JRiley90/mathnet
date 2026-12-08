#!/usr/bin/env python3
"""Independent verification for BT P2 visuals. Recomputes geometry/counts from
verify-data-bt-p2.json + pixel checks on the PNGs. Exit nonzero on failure."""
import json, math, os, sys
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
DATA=json.load(open(os.path.join(HERE,"verify-data-bt-p2.json")))
TR=DATA["transforms"]; COMP=DATA["computed"]
CYAN=(56,225,232); AMBER=(245,185,66); GREEN=(126,224,138); RED=(242,112,89); MUTED=(154,167,199)
fails=[]
def check(name,ok,detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok: fails.append(name)
def load(slug): return np.asarray(Image.open(os.path.join(HERE,f"{slug}.png")).convert("RGB")).astype(int)
def near(img,px,py,colour,tol=110,r=6):
    px,py=int(round(px)),int(round(py)); sub=img[max(0,py-r):py+r+1,max(0,px-r):px+r+1]
    return bool((np.abs(sub-np.array(colour)).sum(axis=2)<tol).any())
def count_colour(img,rect,colour,tol=110):
    (x0,y0),(x1,y1)=rect; sub=img[int(y0):int(y1),int(x0):int(x1)]
    return int((np.abs(sub-np.array(colour)).sum(axis=2)<tol).sum())
def to_px_log(e,x,y):
    x0,y0,x1,y1=e["axes_px"]; (xa,xb),(ya,yb)=e["xlim"],e["ylim"]
    px=x0+(x-xa)/(xb-xa)*(x1-x0); py=y0+(math.log10(yb)-math.log10(y))/(math.log10(yb)-math.log10(ya))*(y1-y0)
    return px,py
def to_px_lin(e,x,y):
    x0,y0,x1,y1=e["axes_px"]; (xa,xb),(ya,yb)=e["xlim"],e["ylim"]
    return x0+(x-xa)/(xb-xa)*(x1-x0), y0+(yb-y)/(yb-ya)*(y1-y0)

# dims
for slug in ["bt-vis-002","bt-vis-005","bt-vis-006","bt-vis-009","bt-vis-013","bt-vis-014","bt-vis-020","bt-vis-021","bt-vis-022","bt-vis-023","bt-vis-024","bt-vis-025"]:
    im=Image.open(os.path.join(HERE,f"{slug}.png")); check(f"{slug}: 1920x1080", im.size==(1920,1080), str(im.size))

# BT002 arrow direction: red pixels on backward lane, arrowhead (left end) red; forward lane cyan
img=load("bt-vis-002"); e=TR["bt-vis-002"]
for i,(p1,p2) in enumerate(e["backward_lanes_px"]):
    check(f"BT002: backward lane {i} runs right->left (x decreases)", p1[0]>p2[0], f"{p1[0]:.0f}->{p2[0]:.0f}")
    check(f"BT002: red arrowhead at hidden end lane {i}", near(img,p2[0],p2[1],RED,r=8))
    mx,my=(p1[0]+p2[0])/2,(p1[1]+p2[1])/2; check(f"BT002: red along backward lane {i}", near(img,mx,my,RED,r=10))
for i,(p1,p2) in enumerate(e["forward_lanes_px"][:2]):
    check(f"BT002: forward lane {i} runs left->right", p1[0]<p2[0])
    mx,my=p1[0]+0.35*(p2[0]-p1[0]),p1[1]+0.35*(p2[1]-p1[1]); check(f"BT002: cyan along forward lane {i}", near(img,mx,my,CYAN,r=8))
check("BT002: hidden=2 inputs=64 in data", e["hidden_units"]==2 and e["inputs_label"]==64)

# BT005 parallelogram recompute
c=COMP["bt-vis-005"]; man=np.array(c["man"]); woman=np.array(c["woman"]); king=np.array(c["king"]); queen=np.array(c["queen"])
check("BT005: queen = king-man+woman exactly", np.allclose(queen, king-man+woman), str(queen))
check("BT005: steps equal", np.allclose(woman-man, queen-king))
check("BT005: parallelogram closes", np.allclose(man+queen, king+woman))
img=load("bt-vis-005"); e=TR["bt-vis-005"]["ax"]
for k,col in [("man",MUTED),("woman",GREEN),("king",AMBER),("queen",CYAN)]:
    px,py=e["points_px"][k]; check(f"BT005: point {k} drawn", near(img,px,py,col,r=8))
# pixel parallelogram: midpoint of diagonals coincide
pm={k:np.array(v) for k,v in e["points_px"].items()}
mid1=(pm["man"]+pm["queen"])/2; mid2=(pm["king"]+pm["woman"])/2
check("BT005: pixel diagonals share midpoint <=2px", np.linalg.norm(mid1-mid2)<=2, f"{np.linalg.norm(mid1-mid2):.2f}px")

# BT006 loop direction
img=load("bt-vis-006"); e=TR["bt-vis-006"]
(p1,p2),(p3,p4)=e["verdict_loop_px"]
check("BT006: verdict loop runs right->left then up to generator", p1[0]>p2[0] and p4[1]<p3[1])
check("BT006: amber on verdict loop", near(img,(p1[0]+p2[0])/2,p1[1],AMBER,r=8))
g1,g2=e["gen_to_samples_px"]; check("BT006: generator->samples cyan", near(img,(g1[0]+g2[0])/2,g1[1],CYAN,r=8))

# BT009 bidirectional
img=load("bt-vis-009"); e=TR["bt-vis-009"]
check("BT009: left source left of mask", e["left_arrow_src_px"][0]<e["mask_centre_px"][0])
check("BT009: right source right of mask", e["right_arrow_src_px"][0]>e["mask_centre_px"][0])
check("BT009: mask amber", near(img,*e["mask_centre_px"],AMBER,r=10))
check("BT009: fill green below mask", near(img,*e["fill_px"],GREEN,r=10) and e["fill_px"][1]>e["mask_centre_px"][1])

# BT013 milestones + pixel markers
c=COMP["bt-vis-013"]
check("BT013: train near-perfect <1000", any(x<1000 and y>=0.99 for x,y in c["train_pts"]))
check("BT013: val flat <=0.05 before 100k", all(y<=0.05 for x,y in c["val_pts"] if x<=100000))
check("BT013: val jump at 1e6", any(x==1000000 and y>0.9 for x,y in c["val_pts"]))
img=load("bt-vis-013"); e=TR["bt-vis-013"]["ax"]
# log-x pixel positions increase
xs=[e["points_px"][k][0] for k in ["train_milestone","val_flat","val_jump"]]
check("BT013: milestone pixels ordered on log axis", xs[0]<xs[1]<xs[2], str([round(x) for x in xs]))
check("BT013: train marker cyan", near(img,*e["points_px"]["train_milestone"],CYAN,r=8))
check("BT013: val jump marker amber", near(img,*e["points_px"]["val_jump"],AMBER,r=8))

# BT014 stage order
c=COMP["bt-vis-014"]; e=TR["bt-vis-014"]
check("BT014: stage order exact", c["stages"]==["supervised fine-tuning on human demonstrations","reward model from human rankings","PPO against the reward model"], str(c["stages"]))
xs=[p[0] for p in e["stage_centres_px"]]; check("BT014: stages left->right", xs[0]<xs[1]<xs[2])

# Tiles 020/021/022
for slug,exp_s,exp_u in [("bt-vis-020",4,2),("bt-vis-021",5,1),("bt-vis-022",5,1)]:
    e=TR[slug]; img=load(slug)
    check(f"{slug}: tile count 6", len(e["tiles_px"])==6)
    check(f"{slug}: solved/unsolved counts", sum(e["solved"])==exp_s and len(e["solved"])-sum(e["solved"])==exp_u)
    for i,(rect,s) in enumerate(zip(e["tiles_px"],e["solved"])):
        g=count_colour(img,rect,GREEN); r=count_colour(img,rect,RED)
        check(f"{slug}: tile {i} colour matches {'solved' if s else 'unsolved'}", (g>r) if s else (r>g), f"green={g} red={r}")
check("BT020: 28<29", TR["bt-vis-020"]["score"]<TR["bt-vis-020"]["threshold"])
check("BT021: 35 equals threshold", TR["bt-vis-021"]["score"]==TR["bt-vis-021"]["threshold"])
img=load("bt-vis-022"); e=TR["bt-vis-022"]
check("BT022: ribbon red present", count_colour(img,e["ribbon_px"],RED)>200, str(count_colour(img,e["ribbon_px"],RED)))

# BT023/025 log bars: pixel top ratios vs log values
for slug,vals in [("bt-vis-023",[13000000,29500,60475]),("bt-vis-025",[175187,299902,76149])]:
    e=TR[slug]["ax"]; img=load(slug)
    for i,v in enumerate(vals):
        px,py=to_px_log(e,i,v)
        # bar top: coloured pixel near predicted top (within bar width)
        col=[CYAN,AMBER,GREEN][i]
        check(f"{slug}: bar {i} top at log({v:,})", near(img,px,py,col,r=9), f"px=({px:.0f},{py:.0f})")
    # heights monotonic in log value
    ys=[to_px_log(e,i,v)[1] for i,v in enumerate(vals)]
    order=np.argsort(vals); check(f"{slug}: taller log value -> higher bar", all(ys[order[k]]>ys[order[k+1]] for k in range(2)) if slug=="bt-vis-025" else ys[0]<ys[2]<ys[1])
check("BT023: rebuild 5h32m in data", COMP["bt-vis-023"]["rebuild"]=="5h32m")

# BT024 lanes/dates
e=TR["bt-vis-024"]; img=load("bt-vis-024")
check("BT024: two lanes distinct y", abs(e["lane1_px"][1]-e["lane2_px"][1])>50)
check("BT024: dates exact", e["dates"]==["27 Sept 2026","6 Oct 2026","10 Oct 2026"])
check("BT024: lane1 cyan lane2 amber", near(img,*e["lane1_px"],CYAN,r=6) and near(img,*e["lane2_px"],AMBER,r=6))
check("BT024: target green", near(img,*e["target_px"],GREEN,r=6))

# BT025 timeline
e=TR["bt-vis-025"]; img=load("bt-vis-025")
check("BT025: timeline left->right", e["timeline_px"][0][0]<e["timeline_px"][1][0])
check("BT025: dates exact", e["dates"]==["20 Nov 2026","21 Nov 2026"])
check("BT025: timeline dots cyan/green", near(img,*e["timeline_px"][0],CYAN,r=8) and near(img,*e["timeline_px"][1],GREEN,r=8))

print(); print("FAILURES:", fails if fails else "none"); sys.exit(1 if fails else 0)
