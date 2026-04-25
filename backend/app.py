from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 🔥 allow frontend to connect

# Dummy storage (replace with DB later)
parking_db = []

@app.route('/park', methods=['POST'])
def park():
    try:
        data = request.get_json()

        vehicle = data.get('vehicleNumber')
        user_type = data.get('userType')

        if not vehicle or not user_type:
            return jsonify({"error": "Missing data"}), 400

        record = {
            "vehicle": vehicle,
            "type": user_type
        }

        parking_db.append(record)

        return jsonify({
            "status": "success",
            "message": "Vehicle parked",
            "data": record
        }), 200

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": "Internal Server Error"}), 500


@app.route('/exit', methods=['POST'])
def exit_vehicle():
    try:
        data = request.get_json()
        vehicle = data.get('vehicleNumber')

        if not vehicle:
            return jsonify({"error": "Vehicle number required"}), 400

        for car in parking_db:
            if car["vehicle"] == vehicle:
                parking_db.remove(car)
                return jsonify({
                    "status": "success",
                    "message": "Vehicle exited"
                }), 200

        return jsonify({"error": "Vehicle not found"}), 404

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": "Internal Server Error"}), 500


if __name__ == '__main__':
    app.run(debug=True)