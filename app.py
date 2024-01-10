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



app = tkinter.Tk()
app.geometry("300x300")
app.title("2S32-EGT215 - COMPUTER VISION PROJECT")

begin_button = tkinter.Button(text="Begin",command=(lambda : webcam()))
begin_button.place(relx=0.5, rely=0.5, anchor="center")

app.mainloop()
