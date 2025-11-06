from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Простая структура данных для теста
schedule_data = {
    "8101б": {
        "чётная": {
            "Понедельник": [
                {
                    "время": "9:00–10:30",
                    "аудитория": "нк-303",
                    "дисциплина": "Основы программирования",
                    "преподаватель": "Блескин Д.А.",
                }
            ]
        },
        "нечётная": {
            "Понедельник": [
                {
                    "время": "9:00–10:30",
                    "аудитория": "нк-303",
                    "дисциплина": "Основы программирования",
                    "преподаватель": "Блескин Д.А.",
                }
            ]
        },
    }
}

# ==== API ====

@app.route("/api/schedule/<group>/<week>")
def get_schedule(group, week):
    group = group.lower()
    week = week.lower()
    if group not in schedule_data:
        return jsonify({"error": "Группа не найдена"}), 404
    if week not in schedule_data[group]:
        return jsonify({"error": "Неделя не найдена"}), 404
    return jsonify(schedule_data[group][week])


@app.route("/api/schedule/<group>/<week>/<day>", methods=["POST"])
def add_subject(group, week, day):
    data = request.json
    required = ["дисциплина", "преподаватель", "время", "аудитория"]
    if not all(k in data for k in required):
        return jsonify({"error": "Некорректные данные"}), 400

    group, week, day = group.lower(), week.lower(), day.capitalize()

    schedule_data.setdefault(group, {}).setdefault(week, {}).setdefault(day, []).append(data)
    return jsonify({"message": "Предмет добавлен"}), 201

# ==== HTML ====

@app.route("/")
def index():
    return render_template("8101BChetnaya.html")

@app.route("/8101b/chetnaya")
def chetnaya():
    return render_template("8101BChetnaya.html")

@app.route("/8101b/nechetnaya")
def nechetnaya():
    return render_template("8101BNeChetnaya.html")

if __name__ == "__main__":
    app.run(debug=True)
