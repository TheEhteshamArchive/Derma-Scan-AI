import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
import tensorflow as tf

model = tf.keras.models.load_model("model/dermascan_model.keras")

class_names = ["eczema", "melanoma", "normal", "warts"]

#Prediction
def predict_image(img_path):
    img = Image.open(img_path).convert("RGB").resize((224, 224))
    img_array = np.array(img, dtype=np.float32) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array, verbose=0)[0]

    index = np.argmax(prediction)
    confidence = float(prediction[index]) * 100

    return class_names[index], confidence

#upload pic stuff
def upload_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
    )

    if file_path:
        img = Image.open(file_path).convert("RGB").resize((320, 320))
        img = ImageTk.PhotoImage(img)

        panel.config(image=img)
        panel.image = img

        label, conf = predict_image(file_path)

        color = "#22c55e" if conf > 75 else "#f59e0b"

        result_label.config(
            text=f"{label.upper()}\nConfidence: {conf:.2f}%",
            fg=color
        )

#GUI
root = tk.Tk()
root.title("DermaScan AI - Medical Skin Analyzer")
root.geometry("600x750")
root.configure(bg="#0b1220")

#tilte
title = tk.Label(
    root,
    text="DermaScan AI",
    font=("Helvetica", 26, "bold"),
    bg="#0b1220",
    fg="white"
)
title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="AI-powered Skin Disease Detection System",
    font=("Helvetica", 12),
    bg="#0b1220",
    fg="#94a3b8"
)
subtitle.pack()

#displaying image
panel = tk.Label(root, bg="#0b1220")
panel.pack(pady=20)

main_frame = tk.Frame(root, bg="#0b1220")
main_frame.pack(expand=True)

btn = tk.Button(
    main_frame,
    text="Upload Skin Image",
    command=upload_image,
    font=("Helvetica", 14, "bold"),
    bg="#2563eb",
    fg="white",
    padx=20,
    pady=10,
    relief="flat",
    activebackground="#1d4ed8"
)
btn.pack(pady=10)

result_label = tk.Label(
    main_frame,
    text="Upload an image to begin diagnosis",
    font=("Helvetica", 16, "bold"),
    bg="#0b1220",
    fg="#38bdf8"
)
result_label.pack(pady=10)

footer = tk.Label(
    root,
    text="For educational use only",
    font=("Helvetica", 9),
    bg="#0b1220",
    fg="#64748b"
)
footer.pack(side="bottom", pady=10)

root.mainloop()