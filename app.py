from flask import Flask, request, jsonify, render_template
from services.calculator import calculate_workers, calculate_materials, calculate_cost
from services.schedule import generate_schedule
from services.blueprint import generate_blueprint
from services.ai_service import get_ai_analysis

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.json

        area = int(data["area"])
        floors = int(data["floors"])

        # Core calculations
        workers = calculate_workers(area, floors)
        materials = calculate_materials(area, floors)
        cost = calculate_cost(area, floors)
        schedule = generate_schedule(area, floors)
        blueprint = generate_blueprint(area, floors)

        # AI Analysis
        ai_analysis = get_ai_analysis(area, floors, workers, materials, cost)

        return jsonify({
            "workers": workers,
            "materials": materials,
            "cost": cost,
            "schedule": schedule,
            "blueprint": blueprint,
            "ai_analysis": ai_analysis
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)