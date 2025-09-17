from flask import Flask, Response, request
import os


app = Flask(__name__)
DATA_DIR = os.environ.get("DATA_DIR", "/data")
persistent_storage_path = os.path.join(DATA_DIR, "log.txt")


def ensure_perisitent_storage():
    os.makedirs(os.path.dirname(persistent_storage_path), exist_ok=True)
    storage_exists = os.path.exists(persistent_storage_path)
    if not storage_exists:
        with open(persistent_storage_path, 'w') as f:
            pass

ensure_perisitent_storage()

@app.route("/log", methods=["GET", "POST"])
def log():
    if request.method == "GET":
        with open(persistent_storage_path, 'r') as f:
            logs = f.read()
            if logs == "":
                logs = "Logs are empty!"
        return Response(logs, mimetype="text/plain")
    
    line = request.get_data(as_text=True)
    if not line:
        return Response("empty body\n", status=400, mimetype="text/plain")
    line = line.rstrip("\r\n") + "\n"
    with open(persistent_storage_path, "a", encoding="utf-8") as f:
        f.write(line)
    return Response(status=204)


if __name__ == "__main__":
    app.run()