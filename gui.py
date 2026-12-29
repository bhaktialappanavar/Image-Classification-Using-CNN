
import tkinter as tk
from tkinter import filedialog
from tkinter import *
from PIL import ImageTk, Image
import numpy as np

# Load the trained model
from keras.models import load_model

model = load_model('models/model.keras')

# CIFAR-10 class labels
classes = {
    0: 'aeroplane',
    1: 'automobile',
    2: 'bird',
    3: 'cat',
    4: 'deer',
    5: 'dog',
    6: 'frog',
    7: 'horse',
    8: 'ship',
    9: 'truck'
}

# Initialize GUI
top = tk.Tk()
top.geometry('800x600')
top.title('Image Classification CIFAR10')
top.configure(background='#CDCDCD')

label = Label(top, background='#CDCDCD', font=('arial', 15, 'bold'))
sign_image = Label(top)


def classify(file_path):
    image = Image.open(file_path).convert('RGB')
    image = image.resize((32, 32))

    image = np.array(image, dtype='float32')
    image = image / 255.0
    image = np.expand_dims(image, axis=0)

    prediction = model.predict(image, verbose=0)
    pred = np.argmax(prediction, axis=1)[0]

    sign = classes[pred]
    label.configure(foreground='#011638', text=sign)


def show_classify_button(file_path):
    classify_b = Button(
        top,
        text="Classify Image",
        command=lambda: classify(file_path),
        padx=10,
        pady=5
    )

    classify_b.configure(
        background='#364156',
        foreground='white',
        font=('arial', 10, 'bold')
    )

    classify_b.place(relx=0.79, rely=0.46)


def upload_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if not file_path:
        return

    uploaded = Image.open(file_path).convert('RGB')

    uploaded.thumbnail((
        int(top.winfo_width() / 2.25),
        int(top.winfo_height() / 2.25)
    ))

    im = ImageTk.PhotoImage(uploaded)

    sign_image.configure(image=im)
    sign_image.image = im

    label.configure(text='')
    show_classify_button(file_path)


upload = Button(
    top,
    text="Upload an image",
    command=upload_image,
    padx=10,
    pady=5
)

upload.configure(
    background='#364156',
    foreground='white',
    font=('arial', 10, 'bold')
)

upload.pack(side=BOTTOM, pady=50)
sign_image.pack(side=BOTTOM, expand=True)
label.pack(side=BOTTOM, expand=True)

heading = Label(
    top,
    text="Image Classification CIFAR10",
    pady=20,
    font=('arial', 20, 'bold')
)

heading.configure(
    background='#CDCDCD',
    foreground='#364156'
)

heading.pack()

top.mainloop()
