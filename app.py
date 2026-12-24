import tkinter as tk

from PIL import Image,ImageDraw
from ia import model

window = tk.Tk()
window.title("Digital Recognition")
window.geometry("400x520")

instructions_label = tk.Label(window, text="Draw a digit between 0 and 9", font=("Arial",16))
instructions_label.pack(pady=15)

canvas = tk.Canvas(window,width=280,height=280,background="black")
canvas.pack(pady=10)

def draw(event):
    r = 6
    x = event.x
    y = event.y
    canvas.create_oval(x-r,y-r,x+r,y+r, fill="white" , outline="white")
    
canvas.bind("<B1-Motion>",draw)

def clear():
    canvas.delete("all")
    result_label.config(text="Draw a digit and click Predict")
    
def predict():
    image = Image.new("L", (280, 280), 0)
    dessin = ImageDraw.Draw(image)
    for point in canvas.find_all():
        x1, y1, x2, y2 = canvas.coords(point)
        dessin.ellipse([x1, y1, x2, y2], fill=255)

    image = image.resize((28, 28))

    pixels = []
    for p in image.tobytes():
        pixels.append(p/255)
    resultat = model.predict([pixels])

    result_label.config(text=f"Prediction: {resultat[0]}")


clear_button = tk.Button(window, text="Clear",font=("Arial",12),command=clear)
clear_button.pack(pady=5)

predict_button = tk.Button(window, text="Predict",font=("Arial",12), command=predict)
predict_button.pack(pady=5)

result_label = tk.Label(window, text="Draw a digit and click Predict", font=("Arial",14))
result_label.pack(pady=10)


window.mainloop()