import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei','SimHei','DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(15, 8.2), dpi=170)
ax.set_xlim(0, 15); ax.set_ylim(0, 8.2); ax.axis('off')
fig.patch.set_facecolor('#0d1117')
ax.set_facecolor('#0d1117')

def box(x,y,w,h,title,sub,color,fs=11):
    p = FancyBboxPatch((x,y),w,h, boxstyle="round,pad=0.08,rounding_size=0.12",
                       linewidth=1.6, edgecolor=color, facecolor=color+'22')
    ax.add_patch(p)
    ax.text(x+w/2, y+h*0.72, title, ha='center', va='center', color='white', fontsize=fs, weight='bold')
    ax.text(x+w/2, y+h*0.33, sub, ha='center', va='center', color='#9aa4b2', fontsize=fs-3)

def arrow(x1,y1,x2,y2,color='#5aa9ff',style='-|>',lw=1.8,ls='-'):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2), arrowstyle=style, mutation_scale=14,
                                  linewidth=lw, color=color, linestyle=ls, shrinkA=0, shrinkB=0))

# ---------- top: 传感器流 (连续实数) ----------
ax.add_patch(Rectangle((0.4,7.35), 14.2, 0.5, facecolor='#1a2330', edgecolor='#2a3a4d'))
ax.text(0.62,7.6,'传感器流  I(t)  —— 连续实数流（任意时刻的实数，无 token）', color='#8fd0ff', fontsize=12, va='center', weight='bold')

# ---------- LNN ----------
box(0.4, 5.0, 3.5, 1.9, 'LNN  液态神经网络', '连续时间  dx/dt = -x/τ + f(x,I,t)\n自己会走：无输入也衰减', '#00d4aa', fs=12)
arrow(2.15,7.35, 2.15,6.95, '#00d4aa', lw=2.2)
ax.text(2.3,7.15,'I(t) 进来（门）', color='#00d4aa', fontsize=9, ha='left')

# 门 (gating) - small on top of LNN
ax.add_patch(FancyBboxPatch((0.4,4.25),3.5,0.5, boxstyle="round,pad=0.05,rounding_size=0.1",
             linewidth=1.2, edgecolor='#ffb347', facecolor='#ffb34722'))
ax.text(2.15,4.5,'门：哪些值得想 / 哪些只过一下', ha='center', va='center', color='#ffd27a', fontsize=9.5)

# ---------- 循环状态 Mamba ----------
box(4.4, 5.0, 2.7, 1.9, 'Mamba / 线性注意力', '对话累积 · 便宜的多走几步\n（O(n) 扫描，状态被 token 推）', '#b48cff', fs=11)
arrow(3.95,5.95, 4.4,5.95, '#b48cff')

# ---------- Transformer ----------
box(8.0, 4.6, 3.3, 2.6, 'Transformer（连续深度）',
    '深 + 可调：中间层 = ODE block\n深度 τ 可调  → 想多深\n低维控制 u 注入  → 心境可写', '#ff6b9d', fs=11)
arrow(7.15,5.95, 8.0,5.95, '#ff6b9d')

# ---------- 输出 ----------
box(12.0, 5.0, 2.6, 1.9, '输出 / 返回', '不阻塞：\n状态一直在走，随时看当下', '#5aa9ff', fs=11)
arrow(11.35,5.95, 12.0,5.95, '#5aa9ff')

# ---------- 后台回路：LNN 自己走 ----------
arrow(6.9,5.0, 6.9,4.1, '#00d4aa', ls='--')
ax.text(6.98,4.5,'状态一直演化（不等返回）', color='#00d4aa', fontsize=9, ha='left')

# ---------- OATTT ----------
box(4.4, 1.5, 3.0, 1.7, 'OATTT', '在线改 LNN 动力学参数\n改“性格倾向”（顽固/易平复）', '#ffd166', fs=11)
arrow(5.9,3.2, 5.9,2.0-0.0, '#ffd166', style='-|>')
ax.text(2.7,1.0,'', color='#fff')

# ---------- 时间轴 ----------
ax.annotate('', xy=(14.7,0.55), xytext=(0.5,0.55), arrowprops=dict(arrowstyle='-|>', color='#556', lw=1.5))
ax.text(7.5,0.2,'时间  t  ——  没有“想完了”这个点；状态一直在走', color='#8892a0', fontsize=10, ha='center')

# ---------- 标注：语义/连续 ----------
ax.text(7.5,3.62,'数学层：形状对得上（投影/拼接）  |  语义层：它是不是“自己的意思”——仍未验证',
        ha='center', color='#c8d0da', fontsize=10)
ax.plot([0.4,14.7],[3.42,3.42], color='#30363d', lw=1)

ax.text(0.5,4.0,'↑ 连续时间输入', color='#00d4aa', fontsize=10)
ax.text(11.6,4.25,'↓ 语义要对上？', color='#ff6b9d', fontsize=10)

plt.tight_layout(pad=0.3)
plt.savefig('architecture_20261216.png', facecolor=fig.get_facecolor(), bbox_inches='tight')
print("saved")
