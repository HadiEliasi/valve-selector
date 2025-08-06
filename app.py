from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/select', methods=['POST'])
def select():
    data = request.get_json()
    dp = float(data.get('dp', 0))
    q = float(data.get('q', 0))

    # Dummy logic for valve selection
    selected_valve = "VRG-KVS-4" if q < 3 else "VRG-KVS-10"

    return jsonify({'result': selected_valve})

if __name__ == '__main__':
    app.run(debug=True)