
from flask import Flask, render_template, jsonify
import csv

app = Flask(__name__)
CSV_FILE = 'sensor_data.csv'

# Thresholds
TEMP_COLD = 10
TEMP_HOT = 40
GAS_DANGER = 80
HUMIDITY_EXTREME = 80


def read_latest():
    try:
        with open(CSV_FILE, 'r') as f:
            rows = list(csv.reader(f))
            if len(rows) <= 1:
                return None
            last = rows[-1]
            return {
                'time': last[0],
                'temp_c': float(last[1]),
                'temp_f': float(last[2]),
                'gas': float(last[3]),
                'humidity': float(last[4])
            }
    except Exception:
        return None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/data')
def data():
    d = read_latest()
    if not d:
        return jsonify({})

    alerts = {
        'temp': 'too cold' if d['temp_c'] < TEMP_COLD else 'too hot' if d['temp_c'] > TEMP_HOT else 'normal',
        'gas': 'danger' if d['gas'] > GAS_DANGER else 'normal',
        'humidity': 'extreme' if d['humidity'] > HUMIDITY_EXTREME else 'normal'
    }

    return jsonify({'data': d, 'alerts': alerts})

@app.route('/history')
def history():
    times, tc, tf, gas, hum = [], [], [], [], []

    try:
        with open(CSV_FILE, 'r') as f:
            rows = list(csv.reader(f))[1:][-50:]
            for r in rows:
                times.append(r[0])
                tc.append(float(r[1]))
                tf.append(float(r[2]))
                gas.append(float(r[3]))
                hum.append(float(r[4]))
    except Exception:
        pass

    return jsonify({
        'time': times,
        'temp_c': tc,
        'temp_f': tf,
        'gas': gas,
        'humidity': hum
    })

if __name__ == '__main__':
    app.run(debug=True)