"""
《新三国》T² 环面求解器 — 完整版
仅满足电视剧【剧】中的地理约束（不要求纠正约束成立）
涵盖 geographic_constraints.md 中所有可编码为空间约束的【剧】条目
"""
import numpy as np
from scipy.optimize import minimize
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import math, time

for f in font_manager.fontManager.ttflist:
    if 'Noto Sans S Chinese' in f.name:
        matplotlib.rcParams['font.sans-serif'] = ['Noto Sans S Chinese', 'DejaVu Sans']
        break
matplotlib.rcParams['axes.unicode_minus'] = False

# ============================================================
# 30 地点 — 覆盖所有【剧】约束中出现的地名
# ============================================================
PLACES = [
    # 核心区域
    '洛阳','长安','许昌','陈留','徐州','小沛','冀州','荆州',
    '汉中','西凉','江东','芒砀山','虎牢关','当阳','官渡',
    '渭水','兖州','潼关','汝南','白马',
    # 扩展 (补齐 doc 中【剧】约束涉及的地点)
    '南郡','夷陵','合肥','建康','黎阳',
    '关中','襄阳','宛城','涿郡','益州',
]
N = len(PLACES); Idx = {p: i for i, p in enumerate(PLACES)}
print(f"Places: {N}")

D = {'N': 0, 'NE': np.pi / 4, 'E': np.pi / 2, 'SE': 3 * np.pi / 4,
     'S': np.pi, 'SW': 5 * np.pi / 4, 'W': 3 * np.pi / 2, 'NW': 7 * np.pi / 4}

# ============================================================
# 约束容器
# ============================================================
dir_pairs = []   # (i, j, target, w, note)
adj_pairs = []   # (i, j, w, note)
ident_pairs = [] # (i, j, w, note)

def DIR(a, d_, b, w=1.0, note=''):
    if a in Idx and b in Idx:
        dir_pairs.append([Idx[a], Idx[b], D[d_], w, note])

def ADJ(a, b, w=1.0, note=''):
    if a in Idx and b in Idx:
        adj_pairs.append([Idx[a], Idx[b], w, note])

def IDENT(a, b, w=1.0, note=''):
    if a in Idx and b in Idx:
        ident_pairs.append([Idx[a], Idx[b], w, note])

# ============================================================
# 逐条录入所有【剧】约束 (标注来源 ID)
# ============================================================

# ---- §1.1 陈留与周边 ----
DIR('洛阳','E','陈留',2,'R01:陈留在洛阳东')
DIR('虎牢关','W','陈留',1,'R03:虎牢关在陈留西')
# R04: 诸侯在陈留会盟 → 陈留是会盟中心
# R05: 孙坚打白马 → 白马在陈留附近
DIR('白马','N','陈留',0.8,'R05:白马在陈留北')

# ---- §1.2 洛阳与周边 ----
# R07: 长安在洛阳西 (剧中有暗示) → 但不强制,(纠)方向
DIR('长安','W','洛阳',2,'R07:长安在洛阳西(剧中也如此)')
DIR('芒砀山','E','长安',1.5,'R09:芒砀山在长安洛阳间①')
DIR('芒砀山','W','洛阳',1.5,'R09:芒砀山在长安洛阳间②')
# R11: 陇山在长安西 → 陇山不在列表中,跳过

# ---- §1.3 徐州与周边 ----
DIR('冀州','N','徐州',2,'R12:袁绍(冀州)在徐州北')
DIR('江东','E','徐州',1,'R14:袁术(用江东/合肥代)在徐州东')
# R17: 徐州乃中原重镇 → 概念性

# ---- §1.4 兖州 ----
IDENT('许昌','兖州',2,'R20:许昌在兖州')
# R22: 兖州=城池 → 概念性

# ---- §1.5 荆州 ----
# R24: 荆州在中原 → 概念性
# R26: 荆州=城池 → 概念性
# R28: 荆州与冀州间无兖豫 → 直接往来 ↓
DIR('荆州','W','冀州',2,'R28/R32:冀州向西直抵荆州')

# ---- §1.6 冀州 ----
# R30: 冀州西至河内 → 河内不在列表中
DIR('汝南','N','冀州',1.5,'R34/R75:汝南在冀州境内①')
DIR('冀州','S','汝南',1,'R34/R79:过了汝南到冀州②')

# ---- §1.7 西凉 ----
DIR('许昌','S','西凉',2,'R37/R40:西凉南下奔袭许昌')
# R39: 西凉到许昌20天 → 距离约束(不编码为方向)

# ---- §1.8 小沛 ----
DIR('小沛','N','徐州',2,'R42:小沛是徐州北大门')
DIR('小沛','S','徐州',2,'R43/R44:小沛在徐州南(南门入)')

# ---- §1.9 芒砀山 ----
# R47+ R48 同上(R09), 芒砀山同时在两处
ADJ('芒砀山','徐州',2,'R48:芒砀山在徐州边上')
ADJ('芒砀山','长安',0.5,'R47:芒砀山近长安(必经)')
ADJ('芒砀山','洛阳',0.5,'R47:芒砀山近洛阳(必经)')

# ---- §1.10 当阳 ----
# R50: 当阳有三郡 → 概念性
IDENT('当阳','虎牢关',2,'R52:当阳=虎牢关')
IDENT('当阳','陈留',2,'R53:当阳=陈留(联军挪移)')
# R54: 当阳乃冀州辖 → 当阳与冀州关联
DIR('当阳','N','冀州',0.5,'R54:当阳乃冀州辖(~方向不精确)')

# ---- §1.11 许昌/许都 ----
# R55: 许昌在兖州 → 已通过 IDENT
DIR('荆州','E','兖州',2,'R57:从兖州东进可抵荆州')

# ---- §1.12 渭水 ----
DIR('渭水','W','许昌',1.5,'R59:渭水在许昌附近')
IDENT('渭水','许昌',1,'R59:渭水=许昌(近到等同)')
# R61: 汉中之战在渭河之滨 → 渭水近汉中
DIR('渭水','S','汉中',0.5,'R61:渭河在汉中附近(南)')

# ---- §1.13 襄阳 ----
# R64: 襄阳是中原重镇 → 概念性
# R63: 襄阳距新野百里 → 距离
DIR('襄阳','S','洛阳',0.5,'R64:襄阳在中原(洛阳以南)')

# ---- §1.14 建康 ----
# R68: 孙权驻地在建康
DIR('建康','E','荆州',1,'R72:从建康到荆州两日水路→建康在荆襄东')
DIR('合肥','N','建康',0.5,'R68+R81:建康在合肥南(孙权驻地)')
# R73: 从荆州到江东不需渡江
DIR('江东','E','荆州',1.5,'R73:荆州到江东陆路直达')
DIR('荆州','W','江东',1,'R73②')

# ---- §1.15 汝南 ----
# R75/R77/R79 已在冀州段

# ---- §1.16 合肥 ----
# R81: 孙权佯攻合肥
# R82: 从南郡到合肥极速救援 → 南郡近合肥? 相反,这是空间扭曲
ADJ('南郡','合肥',0.3,'R82:南郡合肥极速可达(拓扑扭曲)')
DIR('合肥','W','南郡',0.5,'R82②')

# ---- §2.1 地名等式 ----
# A01: 当阳=虎牢关=陈留 → 已覆盖
# A02: 徐州=中原第一雄关 → 概念性
# A03: 兖州=城池 → 概念性
# A04: 荆州=城池 → 概念性
# A05: 冀州=冀州城=邺城 → 概念性
# A06: 许昌=兖州 → 已覆盖
# A07: 汉中=关中+雍凉
IDENT('汉中','关中',1.5,'A07:汉中吞并关中(关中不存在)')
# A08: 潼关在长安西北(应在东)
DIR('潼关','NW','长安',1.5,'A08:潼关在长安西北')

# ---- §2.2 地域归属 ----
DIR('涿郡','N','徐州',1,'A13:涿郡(幽州)在徐州北')

# ---- §5 拓扑关系 ----
ADJ('小沛','徐州',2,'T01:小沛是徐州屏障')
DIR('洛阳','E','虎牢关',1,'T03:虎牢关是入洛阳必经')
# T07 → R47/R48/PATH 芒砀山
# T08: 取荆州必先取南郡
ADJ('南郡','荆州',1,'T08:取荆州必先取南郡(近)')
DIR('南郡','N','荆州',0.5,'T08②:南郡在荆州附近')
# T09: 南郡与夷陵互为犄角
ADJ('南郡','夷陵',1,'T09:南郡夷陵犄角')
DIR('夷陵','W','南郡',0.5,'T09②')
# T15: 汉中居高临下取中原打许昌洛阳
DIR('长安','N','汉中',1,'T15:汉中在南,长安洛阳在北→汉中南面长安')
DIR('洛阳','N','汉中',1,'T15②')
DIR('许昌','N','汉中',0.5,'T15③:汉中南取许昌')

# ---- 零星补充 ----
DIR('官渡','N','许昌',0.5,'Ep69:官渡在许昌北')
DIR('黎阳','N','官渡',0.5,'Ep69:黎阳在官渡北')
DIR('宛城','S','洛阳',0.5,'Ep49:宛城在洛阳南')
DIR('西凉','NW','长安',1.5,'Ep06:西凉在长安西北')
DIR('江东','E','荆州',1.5,'Ep111:江东在荆襄东')

# ============================================================
# 转 numpy
# ============================================================
dir_arr = np.array(dir_pairs, dtype=object) if dir_pairs else np.empty((0, 5))
adj_arr = np.array(adj_pairs, dtype=object) if adj_pairs else np.empty((0, 4))
ident_arr = np.array(ident_pairs, dtype=object) if ident_pairs else np.empty((0, 4))
print(f"DIR:{len(dir_pairs)}  ADJ:{len(adj_pairs)}  IDENT:{len(ident_pairs)}")

# ============================================================
# 向量化损失函数
# ============================================================
IMG = np.array([[dx, dy] for dx in range(-1, 2) for dy in range(-1, 2)])  # 9x2

def t2_loss(params):
    pts = params.reshape(N, 2)
    total = 0.0

    # DIR
    if len(dir_arr) > 0:
        ii = dir_arr[:, 0].astype(int); jj = dir_arr[:, 1].astype(int)
        tg = np.array([float(x) for x in dir_arr[:, 2]])
        ww = np.array([float(x) for x in dir_arr[:, 3]])
        pi = pts[ii]; pj = pts[jj]
        pj_imgs = pj[:, None, :] + IMG[None, :, :]  # [K,9,2]
        vecs = pj_imgs - pi[:, None, :]
        dists = np.linalg.norm(vecs, axis=2)
        bearings = np.arctan2(vecs[:,:,0], vecs[:,:,1])
        bearings = (bearings + 2*np.pi) % (2*np.pi)
        errs = np.abs(bearings - tg[:, None])
        errs = np.minimum(errs, 2*np.pi - errs)
        errs[dists < 1e-6] = np.pi
        best = np.min(errs, axis=1)
        total += np.sum(ww * (best / np.pi))

    # ADJ
    for row in adj_arr:
        i, j, w = int(row[0]), int(row[1]), row[2]
        ds = np.linalg.norm(pts[j] + IMG - pts[i], axis=1)
        total += w * np.min(ds)

    # IDENT
    for row in ident_arr:
        i, j, w = int(row[0]), int(row[1]), row[2]
        ds = np.linalg.norm(pts[j] + IMG - pts[i], axis=1)
        total += w * np.min(ds)

    # 轻微正则化
    for i in range(N):
        for j in range(i+1, N):
            d = np.min(np.linalg.norm(pts[j] + IMG - pts[i], axis=1))
            if d < 0.015:
                total += 0.01 * (0.015 - d)
    return total

# ============================================================
# 优化
# ============================================================
def solve(restarts=12):
    print(f"\n=== T² Solver ({restarts} restarts) ===")
    best_x, best_loss = None, float('inf')

    init_map = {
        '洛阳':(0.44,0.60),'长安':(0.44,0.60),'许昌':(0.47,0.41),
        '陈留':(0.61,0.60),'徐州':(0.44,0.60),'小沛':(0.44,0.60),
        '冀州':(0.46,0.00),'荆州':(0.44,0.20),'汉中':(0.44,0.49),
        '西凉':(0.47,0.58),'江东':(0.95,0.20),'芒砀山':(0.44,0.60),
        '虎牢关':(0.61,0.60),'当阳':(0.61,0.60),'官渡':(0.47,0.76),
        '渭水':(0.47,0.41),'兖州':(0.47,0.41),'潼关':(0.29,0.75),
        '汝南':(0.45,0.47),'白马':(0.61,0.76),
        '南郡':(0.44,0.19),'夷陵':(0.43,0.19),'合肥':(0.95,0.20),
        '建康':(0.93,0.31),'黎阳':(0.47,0.78),'关中':(0.44,0.49),
        '襄阳':(0.44,0.35),'宛城':(0.43,0.45),'涿郡':(0.44,0.90),
        '益州':(0.43,0.10),
    }

    for r in range(restarts):
        pts = np.zeros(N * 2)
        for name in PLACES:
            if name in init_map:
                x, y = init_map[name]
                i = Idx[name]
                pts[i*2] = x + np.random.uniform(-0.04, 0.04)
                pts[i*2+1] = y + np.random.uniform(-0.04, 0.04)

        t0 = time.time()
        # 直接用 L-BFGS-B
        res = minimize(t2_loss, pts, method='L-BFGS-B',
                       bounds=[(0, 1)] * (N * 2),
                       options={'maxiter': 800, 'ftol': 1e-8})
        elapsed = time.time() - t0
        print(f"  R{r+1:2d}: loss={res.fun:.4f} ({elapsed:.1f}s)")
        if res.fun < best_loss:
            best_loss = res.fun
            best_x = res.x

    pts = np.clip(best_x.reshape(N, 2), 0, 1)
    print(f"  Best: {best_loss:.4f}")
    return pts, best_loss

# ============================================================
# 诊断
# ============================================================
def diagnose(pts):
    print("\n=== DIR Constraints ===")
    errs_all = []
    for row in dir_arr:
        i, j, target, w, note = int(row[0]), int(row[1]), row[2], row[3], row[4]
        pj_imgs = pts[j] + IMG
        vecs = pj_imgs - pts[i]
        dists = np.linalg.norm(vecs, axis=1)
        bearings = np.arctan2(vecs[:,0], vecs[:,1])
        bearings = (bearings + 2*np.pi) % (2*np.pi)
        errs = np.abs(bearings - target)
        errs = np.minimum(errs, 2*np.pi - errs)
        errs[dists < 1e-6] = np.pi
        best_idx = np.argmin(errs)
        best_err = errs[best_idx]
        best_img = IMG[best_idx]
        deg = np.degrees(best_err)
        errs_all.append(deg)
        s = 'OK' if deg < 30 else ('~' if deg < 60 else 'XX')
        dn = {v:k for k,v in D.items()}.get(round(target,5), f'{np.degrees(target):.0f}deg')
        istr = f' img({int(best_img[0]):+d},{int(best_img[1]):+d})' if not np.all(best_img==0) else ''
        print(f"  [{s}] {PLACES[i]:6s}<-{PLACES[j]:6s} {dn:4s}  e={deg:4.0f}deg{istr}  ({note})")

    g=sum(1 for e in errs_all if e<30); o=sum(1 for e in errs_all if 30<=e<60); b=sum(1 for e in errs_all if e>=60)
    print(f"  DIR: {g}OK/{o}~/{(b)}XX of {len(errs_all)}, mean={np.mean(errs_all):.1f}deg")

    print("\n=== ADJ/IDENT ===")
    for tag, arr in [('ADJ',adj_arr),('IDENT',ident_arr)]:
        for row in arr:
            i,j,w,note = int(row[0]),int(row[1]),row[2],row[3]
            ds=np.linalg.norm(pts[j]+IMG-pts[i],axis=1)
            best_d=np.min(ds)
            s='OK' if best_d<0.1 else ('~' if best_d<0.2 else 'XX')
            print(f"  [{s}] [{tag}] {PLACES[i]:6s}<->{PLACES[j]:6s} d={best_d:.3f} ({note})")

# ============================================================
# 可视化
# ============================================================
def plot(pts, loss):
    cols = plt.cm.tab20(np.linspace(0,1,N))
    fig, axes = plt.subplots(1,2, figsize=(20,11))

    ax = axes[0]
    ax.set_title(f'T² Torus — Xin San Guo TV Constraints (loss={loss:.3f})', fontsize=13)
    for i,nm in enumerate(PLACES):
        ax.scatter(pts[i,0], pts[i,1], s=55, color=cols[i], edgecolors='black', linewidth=0.4, zorder=10)
        ax.annotate(nm, (pts[i,0], pts[i,1]), fontsize=6, textcoords="offset points", xytext=(3,3))
    for dx in [-1,0,1]:
        for dy in [-1,0,1]:
            if dx==0 and dy==0: continue
            for i in range(N):
                ax.scatter(pts[i,0]+dx, pts[i,1]+dy, s=10, alpha=0.1, color=cols[i])
    # 关键连接
    for a,b,cl in [('芒砀山','洛阳','red'),('芒砀山','长安','orange'),
                    ('芒砀山','徐州','lime'),('小沛','徐州','cyan'),
                    ('荆州','冀州','magenta'),('长安','洛阳','blue'),
                    ('渭水','许昌','brown'),('汉中','关中','purple')]:
        if a in Idx and b in Idx:
            ai,bi = Idx[a],Idx[b]
            for dx in range(-1,2):
                for dy in range(-1,2):
                    img = pts[bi]+np.array([dx,dy])
                    d = np.linalg.norm(pts[ai]-img)
                    if d < 0.5:
                        ax.arrow(pts[ai,0], pts[ai,1], img[0]-pts[ai,0], img[1]-pts[ai,1],
                                 color=cl, alpha=0.4, width=0.003, head_width=0.012, length_includes_head=True)
    ax.set_xlim(-0.1,1.6); ax.set_ylim(-0.1,1.6)
    ax.set_xlabel('East'); ax.set_ylabel('North'); ax.set_aspect('equal')

    # 误差图
    ax2 = axes[1]
    ax2.set_title('Direction Constraint Errors', fontsize=13)
    errs=[]; labels=[]
    for row in dir_arr:
        i,j,target,w,note = int(row[0]),int(row[1]),row[2],row[3],row[4]
        pj_imgs = pts[j]+IMG
        vecs = pj_imgs-pts[i]
        dists = np.linalg.norm(vecs,axis=1)
        bearings = np.arctan2(vecs[:,0],vecs[:,1])
        bearings = (bearings+2*np.pi)%(2*np.pi)
        e = np.abs(bearings-target)
        e = np.minimum(e, 2*np.pi-e)
        e[dists<1e-6] = np.pi
        best = np.min(e); best_idx = np.argmin(e); img = IMG[best_idx]
        errs.append(np.degrees(best))
        dn = {v:k for k,v in D.items()}.get(round(target,5),f'{np.degrees(target):.0f}')
        ims = f'[{int(img[0]):+d},{int(img[1]):+d}]' if not np.all(img==0) else ''
        labels.append(f'{PLACES[i]}<-{PLACES[j]}({dn}) {ims}')
    order = np.argsort(errs)[::-1]
    errs=[errs[o] for o in order]; labels=[labels[o] for o in order]
    clrs=['green' if e<30 else 'orange' if e<60 else 'red' for e in errs]
    ax2.barh(range(len(errs)),errs,color=clrs,height=0.6)
    ax2.set_yticks(range(len(errs))); ax2.set_yticklabels(labels,fontsize=4)
    ax2.axvline(30,color='green',ls='--',lw=1); ax2.axvline(60,color='orange',ls='--',lw=1)
    g=sum(1 for e in errs if e<30); o=sum(1 for e in errs if 30<=e<60); b=sum(1 for e in errs if e>=60)
    ax2.text(0.98,0.02,f'OK:{g} ~:{o} XX:{b}',transform=ax2.transAxes,ha='right',
             bbox=dict(boxstyle='round',facecolor='wheat'))
    ax2.set_xlabel('Error (deg)')

    plt.tight_layout()
    plt.savefig('map_t2_full.png', dpi=180, bbox_inches='tight')
    print("\n  Saved map_t2_full.png")
    plt.close()

# ============================================================
# Main
# ============================================================
if __name__ == '__main__':
    print("="*60)
    print("Xin San Guo T² Solver — Full TV Constraints")
    print("="*60)
    pts, loss = solve(restarts=4)
    diagnose(pts)
    plot(pts, loss)

    print("\n=== T² Coords ===")
    for i,nm in enumerate(PLACES):
        print(f"  {nm:6s}: ({pts[i,0]:.4f}, {pts[i,1]:.4f})")
    print("\nDone!")
