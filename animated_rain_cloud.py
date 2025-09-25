import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import pandas as pd
from matplotlib.patches import Ellipse

tide_data = pd.read_csv('tides_processed.csv')
tide_level = tide_data['tide_level'].values if 'tide_level' in tide_data.columns else tide_data.iloc[:, 1].values

fig, ax = plt.subplots(figsize=(8, 6))
ax.set_xlim(0, 10)
ax.set_ylim(0, 8)
ax.axis('off')
fig.patch.set_facecolor('black')
ax.set_facecolor('black')

 # 绘制更多白云
cloud_x = np.linspace(1.5, 8.5, 12)
cloud_y = np.random.uniform(6, 7.3, 12)
for cx, cy in zip(cloud_x, cloud_y):
    ax.add_patch(plt.Circle((cx, cy), np.random.uniform(0.5, 0.9), color='white', alpha=0.92, zorder=2))





# 雨滴参数
max_drops = 30  # 最大雨滴数
rain_color = '#3399FF'


# 初始化雨滴（椭圆状，分散范围更广）
raindrops = []
drop_x = np.random.uniform(0.2, 9.8, max_drops)
drop_y = np.random.uniform(4.8, 7.5, max_drops)
for i in range(max_drops):
    drop = ax.add_patch(Ellipse((drop_x[i], drop_y[i]), 0.22, 0.45, color=rain_color, alpha=0.0, zorder=1))
    raindrops.append(drop)

# 动画更新函数
def animate(frame):
    idx = frame % len(tide_level)
    # 动态调整雨滴大小，范围更大 0.08~0.7
    drop_width = 0.08 + 0.62 * (tide_level[idx] / (tide_level.max() + 1e-6))
    drop_height = 0.15 + 1.1 * (tide_level[idx] / (tide_level.max() + 1e-6))
    for i, drop in enumerate(raindrops):
        y_start = drop_y[i]
        y = y_start - (frame % 40) * 0.18
        drop.center = (drop_x[i], y)
        drop.width = drop_width
        drop.height = drop_height
        if y < 1.2:
            drop.set_alpha(max(0, 0.8 - (1.2 - y) * 0.7))
        else:
            drop.set_alpha(0.8)
    # 左下角显示潮汐数据
    if hasattr(animate, 'rain_text'):
        animate.rain_text.set_text(f'Tide Level: {tide_level[idx]}')
    return raindrops + ([animate.rain_text] if hasattr(animate, 'rain_text') else [])

# 左下角降雨量文本
animate.rain_text = ax.text(0.5, 0.5, '', fontsize=18, color='#3399FF', ha='left', va='bottom', zorder=10)

ani = animation.FuncAnimation(fig, animate, frames=len(tide_level)*2, interval=100, blit=True)
plt.show()
