import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 设置图形大小
plt.figure(figsize=(12, 6))

# 创建两个子图
ax1 = plt.subplot(2, 1, 1)  # 纯净正弦波
ax2 = plt.subplot(2, 1, 2)  # 带噪声的正弦波

# 设置坐标轴范围
ax1.set_xlim(0, 10)
ax1.set_ylim(-1.5, 1.5)
ax1.set_ylabel("Amplitude")
ax1.set_title("Clean Sine Wave")
ax1.grid(True)

ax2.set_xlim(0, 10)
ax2.set_ylim(-1.5, 1.5)
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Amplitude")
ax2.set_title("Noisy Sine Wave")
ax2.grid(True)

# 初始化线条
line1, = ax1.plot([], [], 'b-', linewidth=2)  # 纯净正弦波
line2, = ax2.plot([], [], 'r-', linewidth=2)  # 带噪声的正弦波

# 初始化数据
x_data = []
y_clean = []
y_noisy = []

# 动画更新函数
def update(frame):
    current_time = frame * 0.05  # 时间步长
    
    # 计算纯净正弦波
    clean_value = np.sin(2 * np.pi * 1 * current_time)  # 1Hz 正弦波
    
    # 添加高斯噪声（均值为0，标准差为0.2）
    noise = np.random.normal(0, 0.2, 1)[0]
    noisy_value = clean_value + noise
    
    # 存储数据
    x_data.append(current_time)
    y_clean.append(clean_value)
    y_noisy.append(noisy_value)
    
    # 限制数据点数量（避免内存爆炸）
    if len(x_data) > 500:
        x_data.pop(0)
        y_clean.pop(0)
        y_noisy.pop(0)
    
    # 更新线条数据
    line1.set_data(x_data, y_clean)
    line2.set_data(x_data, y_noisy)
    
    # 动态调整 x 轴范围（滚动显示最近 10 秒）
    if current_time > 10:
        ax1.set_xlim(current_time - 10, current_time)
        ax2.set_xlim(current_time - 10, current_time)
    
    return line1, line2

# 创建动画
ani = FuncAnimation(
    plt.gcf(),  # 获取当前图形
    update,
    frames=np.arange(0, 100000),  # 足够大的帧数
    interval=50,  # 更新间隔 (ms)
    blit=True,  # 优化渲染
    cache_frame_data=False
)

plt.tight_layout()  # 自动调整子图间距
plt.show()

