import csv
import matplotlib.pyplot as plt
import matplotlib.animation as animation

CSV_FILE = 'sensor_data.csv'

def read_csv():
    times, tc, tf, gas, hum = [], [], [], [], []

    try:
        with open(CSV_FILE, 'r') as f:
            reader = csv.reader(f)
            rows = list(reader)[1:]   # skip header

            for row in rows[-20:]:
                times.append(row[0])
                tc.append(float(row[1]) if row[1] else 0)
                tf.append(float(row[2]) if row[2] else 0)
                gas.append(float(row[3]) if row[3] else 0)
                hum.append(float(row[4]) if row[4] else 0)

    except FileNotFoundError:
        pass

    return times, tc, tf, gas, hum


def auto_ylim(values, min_val, padding=5):
    """Automatically zoom out but never zoom in"""
    if not values:
        return min_val, min_val + 50

    max_val = max(values)
    upper = max(min_val + 50, max_val + padding)
    return min_val, upper


def update(frame):
    t, tc, tf, g, h = read_csv()

    ax1.cla()
    ax2.cla()
    ax3.cla()
    ax4.cla()

    # Temperature Celsius
    ymin, ymax = auto_ylim(tc, 0)
    ax1.plot(t, tc, marker='o')
    ax1.set_title("Temperature (°C)")
    ax1.set_ylim(ymin, ymax)

    # Temperature Fahrenheit
    ymin, ymax = auto_ylim(tf, 32)
    ax2.plot(t, tf, marker='s')
    ax2.set_title("Temperature (°F)")
    ax2.set_ylim(ymin, ymax)

    # Gas Percentage
    ymin, ymax = auto_ylim(g, 0)
    ax3.plot(t, g, marker='^')
    ax3.set_title("Gas (%)")
    ax3.set_ylim(ymin, ymax)

    # Humidity
    ymin, ymax = auto_ylim(h, 0)
    ax4.plot(t, h, marker='v')
    ax4.set_title("Humidity (%)")
    ax4.set_ylim(ymin, ymax)

    for ax in (ax1, ax2, ax3, ax4):
        ax.tick_params(axis='x', rotation=45)
        ax.grid(True)

    plt.tight_layout()


fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))
ani = animation.FuncAnimation(
    fig,
    update,
    interval=1000,
    cache_frame_data=False
)

plt.show()
