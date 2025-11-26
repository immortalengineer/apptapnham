from flask import Flask, render_template, request, redirect, url_for
from ultralytics import YOLO
import os
from werkzeug.utils import secure_filename

# Cấu hình
UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Load mô hình YOLO
model = YOLO("best.pt")  # nhớ dùng đường dẫn tuyệt đối nếu cần

# Kiểm tra đuôi file
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/", methods=["GET", "POST"])
def index():
    result_image = None
    if request.method == "POST":
        if "file" not in request.files:
            return redirect(request.url)
        file = request.files["file"]
        if file.filename == "":
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(file_path)

            # Chạy inference YOLO
            results = model.predict(file_path, save=True, save_txt=False, imgsz=640)
            # Lấy ảnh đã vẽ bbox
            result_image = results[0].plot()
            result_filename = f"result_{filename}"
            result_path = os.path.join(app.config["UPLOAD_FOLDER"], result_filename)
            from PIL import Image
            im = Image.fromarray(result_image)
            im.save(result_path)

            return render_template("index.html", uploaded_image=filename, result_image=result_filename)

    return render_template("index.html", uploaded_image=None, result_image=None)

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(host="0.0.0.0",port=5000,debug=True)
