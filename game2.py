from tkinter.ttk import Combobox
from tkinter import Tk , Button, Label, Entry,Frame,Toplevel
import random
import winsound #صدا

left_time=60
running=False
chance=0


window=Tk()
window.config(bg="#071B16")
menu_frame=Frame(window,bg="#102820")
window.title("game")
window.geometry("500x200")

window.grid_columnconfigure(0,weight=1)
window.grid_columnconfigure(1,weight=1)
window.grid_columnconfigure(2,weight=1)
window.grid_columnconfigure(3,weight=1)
window.grid_columnconfigure(4,weight=1)
window.grid_columnconfigure(5,weight=1)
window.grid_columnconfigure(6,weight=1)
window.grid_columnconfigure(7,weight=1)
window.grid_columnconfigure(8,weight=1)


label_time=Label(window,text="60",fg="#00E676",bg="#071B16",font=("consolas",32,"bold",),width=4)
label_time.grid(row=0,column=0,padx=10,pady=10,sticky="w")  


def check():
    level=combobox_lavel.get()
    if level=="":
        print("please select level")
        return
    match level:
       case "easy":
         check1=entry1.get()+entry2.get()+entry3.get()
       case "medium":
          check1=entry1.get()+entry2.get()+entry3.get()+entry4.get()
       case "hard":
          check1=entry1.get()+entry2.get()+entry3.get()+entry4.get()+entry5.get()
       
        
    if check1==str(number):
       print("win")
       winsound.MessageBeep(winsound.MB_OK)
       global running
       running=False
       label_time.config(text="win")
       gasse_butten.config(state="disabled")
       button_start.config(text="start")
    else:
       winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
       Luck()
       if chance <= 0:
        return
       print("try again")
       for i in range(len(check1)):
         if check1[i]==str(number)[i]:
              color="#00C853"
         elif check1[i]in str(number):
                   color="#FFD600"
         else:
                   color="red"
         entry_color[i].config(bg=color)


gasse_butten=Button(window,width=20,text="check",bg="#00E676",fg="#071B16",font=("Arial", 12, "bold"),activebackground="#69F0AE",activeforeground="#071B16", command=check)
def start():
      global left_time, running
      if running==False:
        left_time=60
        running=True
        gasse_butten.config(state="normal")
        label_time.config(text="60")
        gasse_butten.grid(row=4,column=1,sticky="we",padx=(10,10),pady=(10,10))
        button_start.config(text="stop")
        start_level()
        print("level start")
        taimer()
        print("timer estart")
        
       
      else :
         running=False
         button_start.config(text="start")
         left_time=60
         label_time.config(text=60)
         gasse_butten.grid_remove()


def taimer():
    global left_time,running
    if left_time>0 and running  :
        left_time-=1
        label_time.config(text=left_time)
        window.after(1000,taimer)
    else:
     running=False
     label_time.config(text="lose")
     gasse_butten.config(state="disabled")
     button_start.config(text="start")


def start_level():
   global number,chance
   level=combobox_lavel.get()
   for entry in entry_color:
    entry.config(bg="#193D30")
   number=random.randint(100,999)
   match level:
      case "easy":
        number=random.randint(100,999)
        entry1.config(state="normal",width=20)
        entry2.config(state="normal",width=20)
        entry3.config(state="normal",width=20)
        entry4.grid_remove()
        entry5.grid_remove()
        entry6.grid_remove()
        chance=5
        label_Luck.config(text=chance)
      case "medium":
         window.geometry("500x300")
         number=random.randint(1000,9999)
         entry1.config(state="normal",width=20,)
         entry2.config(state="normal",width=20,)
         entry3.config(state="normal",width=20,)
         entry4.grid(row=3,column=1,padx=0,pady=1,sticky="we")
         entry4.config(state="normal",width=20)
         entry5.grid_remove()
         entry6.grid_remove()
         chance=6
         label_Luck.config(text=chance)
      case "hard":
         window.geometry("500x300")
         number=random.randint(100000,999999)
         entry1.config(state="normal",width=20)
         entry2.config(state="normal",width=20)
         entry3.config(state="normal",width=20)
         entry4.grid(row=3,column=0,padx=0,pady=0,sticky="w",)
         entry4.config(state="normal",width=20)
         entry5.grid(row=3,column=1,padx=0,pady=0,sticky="we")
         entry5.config(state="normal",width=20)
         entry6.grid(row=3,column=2)
         entry6.config(state="normal",width=20)
         gasse_butten.grid(row=4,column=1,sticky="we")

         chance=7
         label_Luck.config(text=chance)

def Luck():
    global chance, running
    chance-=1
    label_Luck.config(text=chance)
    if chance<=0:
        winsound.MessageBeep(winsound.MB_ICONHAND)
        label_Luck.config(text="lose")
        gasse_butten.config(state="disabled")
        running=False
        button_start.config(text="start")

def help_game():

    help_window=Toplevel(window)
    
    help_window.title("help")
    Label(help_window,text="Welcome to the number guessing game!").pack(pady=10)
    Label(help_window,text="Guess the secret number.").pack(pady=5)
    Label(help_window,text="You have limited chances.").pack(pady=5)
    Label(help_window,text="You have 60 seconds.").pack(pady=5)

def toggle():
   if menu_frame.winfo_viewable():
       menu_frame.grid_remove()
   else:  
       menu_frame.grid(row=1, column=4, sticky="e")
    
       

button_start=Button(window,text="start",bg="#087F5B",fg="white",width=30,command=start,font=("Arial", 12, "bold"),activebackground="#00E676",activeforeground="#071B16")
button_start.grid(row=0,column=1,padx=(0,10),pady=(0,10),sticky="w")


entry1=Entry(window,width=20,bg="#193D30", fg="white", insertbackground="white", font=("Consolas", 18, "bold"), justify="center")
entry1.grid(row=2,column=0,padx=0,pady=0,sticky="w")


entry2=Entry(window,width=20,bg="#193D30", fg="white", insertbackground="white", font=("Consolas", 18, "bold"), justify="center")
entry2.grid(row=2,column=1,padx=0,pady=0,sticky="we")


entry3=Entry(window,width=20,bg="#193D30", fg="white", insertbackground="white", font=("Consolas", 18, "bold"), justify="center")
entry3.grid(row=2,column=2,padx=0,pady=0,sticky="w")


entry4 = Entry(window, width=20,bg="#193D30", fg="white", insertbackground="white", font=("Consolas", 18, "bold"), justify="center")
entry5 = Entry(window, width=20,bg="#193D30", fg="white", insertbackground="white", font=("Consolas", 18, "bold"), justify="center")
entry6 = Entry(window, width=20,bg="#193D30", fg="white", insertbackground="white", font=("Consolas", 18, "bold"), justify="center")


entry_color=[entry1,entry2,entry3,entry4,entry5,entry6]

label_Luck=Label(window,text="05 / 05",fg="#00E676",bg="#102820",font=("Consolas",18,"bold"),padx=15,pady=8,relief="solid",bd=2)
label_Luck.grid(row=0,column=2,padx=10,pady=10,sticky="e")


combobox_lavel=Combobox(window,values=("easy","medium","hard"),state="readonly",width=46)
combobox_lavel.grid(row=1,column=1,padx=(0,10),pady=(0,10),sticky="w")

menu_button=Button(window,fg="#000000",text="☰",command=toggle)
menu_button.grid(row=0,column=4,sticky="e",padx=0,pady=0)

Button(menu_frame,text="help",command=help_game).pack()


window.mainloop()