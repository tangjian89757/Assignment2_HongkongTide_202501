import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import to_rgb

# 📊 Load and clean tidal data
df = pd.read_csv('hongkong_tide_2025.csv', header=None, names=['datetime', 'height'])
df['datetime'] = pd.to_datetime(df['datetime'], format='%Y-%m-%d %H:%M')
df['height'] = df['height'].astype(str).str.replace(r'[^\d\.]', '', regex=True).astype(float)
df.dropna(inplace=True)

# 🔁 Interpolation between data points
interpolation_steps = 10
timestamps = df['datetime'].tolist()
heights = df['height'].tolist()
interp_times, interp_heights = [], []

for i in range(len(heights) - 1):
    h1, h2 = heights[i], heights[i + 1]
    t1, t2 = timestamps[i], timestamps[i + 1]
    for j in range(interpolation_steps):
        ratio = j / interpolation_steps
        interp_heights.append(h1 + (h2 - h1) * ratio)
        interp_times.append(t1 + (t2 - t1) * ratio)

# 🎨 Visualization parameters
x = np.linspace(0, 20, 500)
center_x = 10
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor('black')
ax.set_facecolor('black')
ax.set_xlim(0, 20)
ax.set_ylim(-5, 5)
ax.axis('off')

# 🌈 Define time-based color anchors
time_colors = {
    0:  to_rgb("#000033"),   # midnight
    6:  to_rgb("#191970"),   # early dawn
    9:  to_rgb("#87CEFA"),   # morning
    17: to_rgb("#00BFFF"),   # afternoon
    20: to_rgb("#4169E1"),   # dusk
    24: to_rgb("#000033")    # night again
}

# 🌈 Interpolate color based on hour
def get_ocean_color(hour):
    keys = sorted(time_colors.keys())
    for i in range(len(keys) - 1):
        h1, h2 = keys[i], keys[i + 1]
        if h1 <= hour <= h2:
            ratio = (hour - h1) / (h2 - h1)
            c1, c2 = time_colors[h1], time_colors[h2]
            return tuple((1 - ratio) * np.array(c1) + ratio * np.array(c2))
    return time_colors[0]

# ⛵ Draw boat shape
def draw_boat(ax, x_pos, y_pos):
    boat_x = [x_pos - 0.5, x_pos, x_pos + 0.5]
    boat_y = [y_pos, y_pos + 0.3, y_pos]
    ax.fill(boat_x, boat_y, color='white', alpha=0.9)
    sail_x = [x_pos, x_pos, x_pos + 0.3]
    sail_y = [y_pos + 0.3, y_pos + 1.0, y_pos + 0.6]
    ax.fill(sail_x, sail_y, color='deepskyblue', alpha=0.8)

# 🎞️ Frame update function
def update(frame):
    ax.clear()
    ax.set_facecolor('black')
    ax.set_xlim(0, 20)
    ax.set_ylim(-5, 5)
    ax.axis('off')

    height = interp_heights[frame]
    timestamp = interp_times[frame]
    hour = timestamp.hour + timestamp.minute / 60
    phase = frame / len(interp_heights) * 2 * np.pi

    # 🌊 Generate wave shape
    wave = np.sin(x * 0.5 + phase) * 0.8 + height

    # 🌈 Get interpolated ocean color
    base_color = get_ocean_color(hour)

    # 🌊 Fill wave area with gradient layers
    for i in range(100):
        alpha = 0.01 + i * 0.008
        depth = i * 0.05
        shade = tuple(np.clip(np.array(base_color) * (1 - i / 120), 0, 1))
        ax.fill_between(x, wave - depth, wave - depth - 0.05,
                        color=shade, alpha=alpha)

    # ⛵ Boat floats at wave peak at center_x
    center_index = np.argmin(np.abs(x - center_x))
    boat_y = wave[center_index]
    draw_boat(ax, center_x, boat_y)

    # 📎 Tide height indicator
    ax.text(1, 4.2, f"Tide Height: {height:.2f} m", fontsize=12, color='white')
    ax.text(1, 3.9, f"Time: {timestamp.strftime('%Y-%m-%d %H:%M')}", fontsize=10, color='white')

# ▶️ Create animation
ani = animation.FuncAnimation(fig, update, frames=len(interp_heights), interval=100, repeat=False)

# 📺 Display animation
plt.show()
