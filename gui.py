import os
import cv2
import math
import webbrowser
from gtts import gTTS
from pathlib import Path
from ultralytics import YOLO
from PIL import Image, ImageTk 
from playsound import playsound
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage, Label

# --------------------------------------------------

OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / Path(r"./assets/frame0")

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)

# --------------------------------------------------

model = YOLO(r"best.pt")
classNames = ["BALL", "BLOCK", "DOG", "LYING", "MAT", "PLANK", "SITTING", "STANDING", "TREE", "WARRIOR1", "WARRIOR2"]

# --------------------------------------------------

def start():

    canvas.delete(image_1)   
      
    label_widget = Label(window) 
    label_widget.place(width=500,height=600) 

	# Capture the video frame by frame 
    _, frame = vid.read() 

    # Resize the frame
    frame = cv2.resize(frame, (500, 600))

    #Flip 
    frame = cv2.flip(frame, 1)

    results = model(frame, stream=True, verbose=False)

    # coordinates
    for r in results:
        boxes = r.boxes

        for box in boxes:
            
            # bounding box
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2) # convert to int values

            # class name
            cls = int(box.cls[0])

            # confidence
            confidence = math.ceil(box.conf[0]*100)

            # object details
            font = cv2.FONT_HERSHEY_SIMPLEX
            fontScale = 1
            thickness = 2

            if (classNames[cls] == "BALL") | (classNames[cls] == "BLOCK") | (classNames[cls] == "MAT"):
                color_box = (195, 153, 153)
                org = [x1+3, y2-7]

            elif (classNames[cls] == "LYING") | (classNames[cls] == "SITTING") | (classNames[cls] == "STANDING"):
                color_box = (222, 140, 123)
                org = [x1+3, y2-7]

            elif (classNames[cls] == "DOG") | (classNames[cls] == "PLANK") | (classNames[cls] == "TREE") | (classNames[cls] == "WARRIOR1") | (classNames[cls] == "WARRIOR2"):
                org = [x1, y1-5]
                if confidence <= 50:
                    color_box = (29, 62, 199)
                    tts.red()

                elif confidence <= 75:
                    color_box = (69, 172, 244)
                    tts.yellow()

                elif confidence <= 100:
                    color_box = (0, 255, 0)
                    tts.green()

                cv2.putText(frame, f'{confidence}%', (x1+4, y1+29), font, fontScale, color_box, thickness) #confidence


            cv2.rectangle(frame, (x1, y1), (x2, y2), color_box, 3) #box
            cv2.putText(frame, classNames[cls], org, font, fontScale, color_box, thickness) #class


	# Convert image from one color space to other 
    opencv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)

	# Capture the latest frame and transform to image 
    captured_image = Image.fromarray(opencv_image) 

	# Convert captured image to photoimage 
    photo_image = ImageTk.PhotoImage(image=captured_image) 

	# Displaying photoimage in the label 
    label_widget.photo_image = photo_image 

	# Configure image in the label 
    label_widget.configure(image=photo_image) 

	# Repeat the same process after every 10 seconds 
    label_widget.after(10, start)

    button_2['state'] = 'disabled'

# --------------------------------------------------
    
def html():
    webbrowser.open('index.html')


def gh():
    webbrowser.open('https://github.com/adaptiveboost/cv')

# --------------------------------------------------

class ttsclass:

    language = 'en-gb'

    def welcome(self):

        text = gTTS(text= 'Welcome to Asana! Click get started for more information, or click me to begin.',
                        lang= self.language,
                        slow= False)
        
        text.save('welcome.mp3')
        playsound('welcome.mp3', False)
        os.remove('welcome.mp3')

    
    def red(self):
        
        text = gTTS(text= 'Pose detected! Hold it there...',
                        lang= self.language,
                        slow= False)
        
        text.save('red.mp3')
        playsound('red.mp3')
        os.remove('red.mp3')

    def yellow(self):

        text = gTTS(text= 'Pose detected! Keep it up!',
                        lang= self.language,
                        slow= False)
        
        text.save('yellow.mp3')
        playsound('yellow.mp3')
        os.remove('yellow.mp3')

    def green(self):

        text = gTTS(text= 'Pose detected! Good form!',
                        lang= self.language,
                        slow= False)
        
        text.save('green.mp3')
        playsound('green.mp3')
        os.remove('green.mp3')



# --------------------------------------------------

tts = ttsclass()

# Define a video capture object 
vid = cv2.VideoCapture(0) 

# Declare the width and height in variables 
width, height = 1000,600

# Set the width and height 
vid.set(cv2.CAP_PROP_FRAME_WIDTH, width) 
vid.set(cv2.CAP_PROP_FRAME_HEIGHT, height) 

window = Tk()

tts.welcome()

window.title("2S32-EGT215 - COMPUTER VISION PROJECT")
window.geometry("900x600")
window.configure(bg = "#F3F6F6")

canvas = Canvas(
    window,
    bg = "#F3F6F6",
    height = 600,
    width = 900,
    bd = 0,
    highlightthickness = 0,
    relief = "ridge"
)

canvas.place(x = 0, y = 0)
image_image_1 = PhotoImage(
    file=relative_to_assets("image_1.png"))
image_1 = canvas.create_image(
    250.0,
    300.0,
    image=image_image_1
)

image_image_2 = PhotoImage(
    file=relative_to_assets("image_2.png"))
image_2 = canvas.create_image(
    704.0,
    70.0,
    image=image_image_2
)

canvas.create_text(
    680.0,
    568.0,
    anchor="nw",
    text="23S2 - EGT215 - Computer Vision",
    fill="#7C72E9",
    font=("Inter", 10 * -1)
)

button_image_1 = PhotoImage(
    file=relative_to_assets("button_1.png"))
button_1 = Button(
    image=button_image_1,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: html(),
    relief="flat"
)
button_1.place(
    x=769.0,
    y=360.0,
    width=85.0,
    height=28.0
)

button_image_2 = PhotoImage(
    file=relative_to_assets("button_2.png"))
button_2 = Button(
    image=button_image_2,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: start(),
    relief="flat"
)
button_2.place(
    x=555.0,
    y=279.0,
    width=300.0,
    height=75.0
)

button_image_3 = PhotoImage(
    file=relative_to_assets("button_3.png"))
button_3 = Button(
    image=button_image_3,
    borderwidth=0,
    highlightthickness=0,
    command=lambda: gh(),
    relief="flat"
)
button_3.place(
    x=850.0,
    y=559.0,
    width=30.0,
    height=30.0
)
window.resizable(False, False)
window.mainloop()
