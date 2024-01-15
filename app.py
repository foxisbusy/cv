import webbrowser
import tkinter
import cv2

def webcam():
    cap = cv2.VideoCapture(0)
    cap.set(3,600)
    cap.set(4,600)

    while True:
        ret, img = cap.read()
        cv2.imshow("Webcam", img)

        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


def html():
    webbrowser.open('index.html')

app = tkinter.Tk()
app.geometry("300x300")
app.title("2S32-EGT215 - COMPUTER VISION PROJECT")

help_button = tkinter.Button(text="Help",command=(lambda : html()))
help_button.place(relx=0.5, rely=0.5, anchor="center")

begin_button = tkinter.Button(text="Begin",command=(lambda : webcam()))
begin_button.place(relx=0.5, rely=0.6, anchor="center")

app.mainloop()

