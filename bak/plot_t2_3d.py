"""T² 3D 环面可视化"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import math

for f in font_manager.fontManager.ttflist:
    if 'Noto Sans S Chinese' in f.name:
        matplotlib.rcParams['font.sans-serif'] = ['Noto Sans S Chinese', 'DejaVu Sans']
        break
matplotlib.rcParams['axes.unicode_minus'] = False

# T² 求解结果坐标
PLACES = [
    '洛阳','长安','许昌','陈留','徐州','小沛','冀州','荆州',
    '汉中','西凉','江东','芒砀山','虎牢关','当阳','官渡',
    '渭水','兖州','潼关','汝南','白马'
]
N = len(PLACES); Idx = {p: i for i, p in enumerate(PLACES)}

# 最优解的坐标
coords = np.array([
    [0.4397, 0.6032],  # 洛阳
    [0.4401, 0.6032],  # 长安
    [0.4702, 0.4131],  # 许昌
    [0.6094, 0.6006],  # 陈留
    [0.4399, 0.6032],  # 徐州
    [0.4399, 0.6032],  # 小沛
    [0.4558, 0.0000],  # 冀州
    [0.4396, 0.2055],  # 荆州
    [0.4396, 0.4879],  # 汉中
    [0.4702, 0.5846],  # 西凉
    [0.9530, 0.2055],  # 江东
    [0.4399, 0.6032],  # 芒砀山
    [0.6094, 0.6007],  # 虎牢关
    [0.6094, 0.6006],  # 当阳
    [0.4730, 0.7608],  # 官渡
    [0.4702, 0.4132],  # 渭水
    [0.4702, 0.4132],  # 兖州
    [0.2910, 0.7526],  # 潼关
    [0.4547, 0.4659],  # 汝南
    [0.6093, 0.7617],  # 白马
])

# ============================================================
# 3D 环面嵌入
# T² = S¹ × S¹, 嵌入 R³: 
# (u,v) ∈ [0,2π)² → ((R + r cos v) cos u, (R + r sin v) sin u, r sin v)
# ============================================================
R, r = 2.5, 0.8  # 大环半径, 小环半径

def torus_3d(uv):
    """uv ∈ [0,1)² → R³ 环面坐标"""
    u = uv[:, 0] * 2 * np.pi
    v = uv[:, 1] * 2 * np.pi
    x = (R + r * np.cos(v)) * np.cos(u)
    y = (R + r * np.cos(v)) * np.sin(u)
    z = r * np.sin(v)
    return np.column_stack([x, y, z])

# 生成环面网格
u_grid = np.linspace(0, 2 * np.pi, 120)
v_grid = np.linspace(0, 2 * np.pi, 60)
U, V = np.meshgrid(u_grid, v_grid)
TX = (R + r * np.cos(V)) * np.cos(U)
TY = (R + r * np.cos(V)) * np.sin(U)
TZ = r * np.sin(V)

# 地点 3D 坐标
pts_3d = torus_3d(coords)

# 簇标记
cluster_colors = {
    'middle': '#e74c3c',   # 洛阳/长安/徐州/小沛/芒砀山
    'chenliu': '#3498db',  # 陈留/虎牢关/当阳
    'xuchang': '#2ecc71',  # 许昌/兖州/渭水
    'other': '#f39c12',
}

def get_cluster(name):
    if name in ['洛阳','长安','徐州','小沛','芒砀山']: return 'middle'
    if name in ['陈留','虎牢关','当阳']: return 'chenliu'
    if name in ['许昌','兖州','渭水']: return 'xuchang'
    return 'other'

cluster_rgb = {'middle': (0.91,0.30,0.24), 'chenliu': (0.20,0.60,0.86),
               'xuchang': (0.18,0.80,0.44), 'other': (0.95,0.61,0.07)}

# ============================================================
# 主图: 3D 环面 + 2D 展开
# ============================================================
fig = plt.figure(figsize=(20, 10))

# --- 3D 环面 ---
ax3d = fig.add_subplot(1, 2, 1, projection='3d')
ax3d.set_title('T² Torus — 3D Embedding\nXin San Guo Non-Euclidean Geography', fontsize=15)
ax3d.plot_surface(TX, TY, TZ, alpha=0.08, color='lightblue', linewidth=0, antialiased=True)

for i, nm in enumerate(PLACES):
    cl = cluster_colors[get_cluster(nm)]
    ax3d.scatter(*pts_3d[i], s=80, color=cl, edgecolors='black', linewidth=0.6, zorder=10)
    ax3d.text(pts_3d[i, 0] * 1.12, pts_3d[i, 1] * 1.12, pts_3d[i, 2] * 1.12,
              nm, fontsize=7, ha='center', zorder=11,
              bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.7))

# 绘制 芒砀山 的多重像 (在不同周期)
if '芒砀山' in Idx:
    i_ms = Idx['芒砀山']
    for dx, dy, alpha, style in [(1, 0, 0.5, '--'), (-1, 0, 0.5, ':'), (0, 1, 0.3, '-.'), (0, -1, 0.3, '-.')]:
        img_uv = (coords[i_ms] + np.array([dx, dy])) % 1.0
        img_3d = torus_3d(img_uv[np.newaxis, :])[0]
        ax3d.scatter(*img_3d, s=30, alpha=alpha, color='red', edgecolors='none')
        # 从芒砀山到像的线 (在环面上沿网格)
        u0 = coords[i_ms, 0] * 2 * np.pi
        v0 = coords[i_ms, 1] * 2 * np.pi
        u1 = u0 + dx * 2 * np.pi
        v1 = v0 + dy * 2 * np.pi
        t = np.linspace(0, 1, 20)
        uu = u0 + t * (u1 - u0)
        vv = v0 + t * (v1 - v0)
        xx = (R + r * np.cos(vv)) * np.cos(uu)
        yy = (R + r * np.cos(vv)) * np.sin(uu)
        zz = r * np.sin(vv)
        ax3d.plot(xx, yy, zz, color='red', alpha=0.3, linewidth=0.8, linestyle=style,
                  label=f'Mangdang img({dx:+d},{dy:+d})' if (dx, dy) == (1, 0) else '')

ax3d.set_xlim(-3.5, 3.5); ax3d.set_ylim(-3.5, 3.5); ax3d.set_zlim(-2, 2)
ax3d.set_box_aspect([1, 1, 0.6])
ax3d.view_init(elev=20, azim=-40)
ax3d.legend(fontsize=7, loc='upper left')

# --- 2D 展开 (标注集群) ---
ax2d = fig.add_subplot(1, 2, 2)
ax2d.set_title('T² Fundamental Domain [0,1)²\n(opposite edges identified)', fontsize=15)

for i, nm in enumerate(PLACES):
    cl = cluster_colors[get_cluster(nm)]
    ax2d.scatter(coords[i, 0], coords[i, 1], s=70, color=cl, edgecolors='black',
                 linewidth=0.5, zorder=10)
    ax2d.annotate(nm, (coords[i, 0], coords[i, 1]), fontsize=7,
                  textcoords="offset points", xytext=(4, 4), zorder=11,
                  bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

# 周期性鬼影
for dx in [-1, 0, 1]:
    for dy in [-1, 0, 1]:
        if dx == 0 and dy == 0: continue
        for i in range(N):
            x = coords[i, 0] + dx
            y = coords[i, 1] + dy
            if -0.3 < x < 1.3 and -0.3 < y < 1.3:
                cl = cluster_colors[get_cluster(PLACES[i])]
                ax2d.scatter(x, y, s=15, alpha=0.08, color=cl)

# 标注簇
for cl_name, xy, label in [
    ('middle', (0.44, 0.72), 'Middle Cluster:\n洛阳/长安/徐州\n小沛/芒砀山'),
    ('chenliu', (0.61, 0.72), 'East Cluster:\n陈留/虎牢关/当阳'),
    ('xuchang', (0.47, 0.32), 'SE Cluster:\n许昌/兖州/渭水'),
]:
    ax2d.annotate(label, xy, fontsize=8, ha='center', va='bottom',
                  bbox=dict(boxstyle='round', facecolor=cluster_rgb[cl_name], alpha=0.2),
                  color=cluster_rgb[cl_name], fontweight='bold')

# 图例
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor=cluster_rgb['middle'], alpha=0.6, label='Middle Cluster'),
    Patch(facecolor=cluster_rgb['chenliu'], alpha=0.6, label='Chenliu Cluster'),
    Patch(facecolor=cluster_rgb['xuchang'], alpha=0.6, label='Xuchang Cluster'),
    Patch(facecolor=cluster_rgb['other'], alpha=0.6, label='Other'),
]
ax2d.legend(handles=legend_elements, fontsize=8, loc='lower right')

ax2d.set_xlim(-0.1, 1.3); ax2d.set_ylim(-0.1, 1.3)
ax2d.set_xlabel('East → (u coordinate)'); ax2d.set_ylabel('North → (v coordinate)')
ax2d.set_aspect('equal')
ax2d.grid(alpha=0.15)

plt.tight_layout()
plt.savefig('map_t2_3d.png', dpi=200, bbox_inches='tight')
print("Saved map_t2_3d.png")
plt.close()

# ============================================================
# 第二张图: 芒砀山多像详图
# ============================================================
fig2, axes = plt.subplots(1, 2, figsize=(18, 8))

# 左: 多像示意
ax = axes[0]
ax.set_title('Mangdang Mountain — Multiple Periodic Images', fontsize=14)
ax.set_xlim(-1.2, 2.2); ax.set_ylim(-1.2, 2.2)
ax.set_aspect('equal')
ax.grid(alpha=0.2)
ax.set_xlabel('East'); ax.set_ylabel('North')

# 曼德勃罗集式展示: 所有(-2..2)²范围内的周期像
ms = coords[Idx['芒砀山']]
for dx in range(-2, 3):
    for dy in range(-2, 3):
        img = ms + np.array([dx, dy])
        alpha = 0.8 if (dx, dy) == (0, 0) else 0.3
        size = 80 if (dx, dy) == (0, 0) else 20
        ax.scatter(img[0], img[1], s=size, color='red', alpha=alpha,
                   edgecolors='black' if (dx, dy) == (0, 0) else 'none',
                   linewidth=0.5)

lx, ly = coords[Idx['洛阳']]; ax.scatter(lx, ly, s=100, color='blue', edgecolors='black', linewidth=0.8, marker='s')
ax.annotate('洛阳\n(anchor)', (lx, ly), fontsize=10, ha='center',
            bbox=dict(boxstyle='round', facecolor='lightblue'))

# 标注不同像的方位
directions = {
    (-1, 0): ('W ←', '芒砀山在洛阳西\n[Ep36剧]'),
    (1, 0): ('→ E', '芒砀山在洛阳东\n[Ep72剧: 在徐州附近]'),
    (0, 1): ('↑ N', ''),
    (0, -1): ('↓ S', ''),
}
for (dx, dy), (arrow, desc) in directions.items():
    img = ms + np.array([dx, dy])
    ax.annotate(f'{arrow}\n{desc}', (img[0], img[1]), fontsize=8, ha='center',
                textcoords="offset points", xytext=(0, -25 if dy >= 0 else 25),
                bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

# 从洛阳到各芒砀山像的箭头
for dx, dy, cl in [(-1, 0, 'orange'), (1, 0, 'cyan'), (0, 1, 'green'), (0, -1, 'purple')]:
    img = ms + np.array([dx, dy])
    ax.arrow(lx, ly, img[0] - lx, img[1] - ly, color=cl, alpha=0.5, width=0.015,
             head_width=0.06, length_includes_head=True)

ax.annotate('芒砀山\n(base)', (ms[0], ms[1]), fontsize=10, ha='center',
            bbox=dict(boxstyle='round', facecolor='lightcoral'))

# 右: 小沛多像
ax2 = axes[1]
ax2.set_title('Xiaopei — North AND South of Xuzhou', fontsize=14)
ax2.set_xlim(-0.5, 1.8); ax2.set_ylim(-0.5, 1.8)
ax2.set_aspect('equal')
ax2.grid(alpha=0.2)
ax2.set_xlabel('East'); ax2.set_ylabel('North')

xz = coords[Idx['徐州']]
xp = coords[Idx['小沛']]

for dx in range(-1, 2):
    for dy in range(-1, 2):
        img = xp + np.array([dx, dy])
        alpha = 0.8 if (dx, dy) == (0, 0) else 0.3
        size = 80 if (dx, dy) == (0, 0) else 20
        ax2.scatter(img[0], img[1], s=size, color='cyan', alpha=alpha,
                    edgecolors='black' if (dx, dy) == (0, 0) else 'none', linewidth=0.5)

ax2.scatter(xz[0], xz[1], s=100, color='orange', edgecolors='black', linewidth=0.8, marker='D')
ax2.annotate('徐州\n(anchor)', (xz[0], xz[1]), fontsize=10, ha='center',
             bbox=dict(boxstyle='round', facecolor='lightyellow'))

# 北像和南像
for dx, dy, label, cl in [(0, 1, 'N ↑\n[Ep43: 北大门]', 'green'),
                            (0, -1, '↓ S\n[Ep43: 南门入]', 'purple')]:
    img = xp + np.array([dx, dy])
    ax2.annotate(label, (img[0], img[1]), fontsize=9, ha='center',
                 bbox=dict(boxstyle='round', facecolor=cl, alpha=0.3))
    ax2.arrow(xz[0], xz[1], img[0] - xz[0], img[1] - xz[1], color=cl, alpha=0.5,
              width=0.015, head_width=0.06, length_includes_head=True)

ax2.annotate('小沛\n(base)', (xp[0], xp[1]), fontsize=10, ha='center',
             bbox=dict(boxstyle='round', facecolor='lightcyan'))

plt.suptitle('How T² Resolves Geographic Paradoxes via Periodic Images', fontsize=16, y=1.02)
plt.tight_layout()
plt.savefig('map_t2_details.png', dpi=200, bbox_inches='tight')
print("Saved map_t2_details.png")
plt.close()

print("Done!")
