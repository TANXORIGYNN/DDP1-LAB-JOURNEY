import tkinter as tk
import tkinter.messagebox as tkmsg
import random as nm 
import random

class MyApp(tk.Frame):
    def __init__(self, master = None):
        super().__init__(master)
        self.pack()
        self.create_widgets()

    # event handler dari button
    def btn_nightmode_clicked(self, event):
        kata_kata = nm.choice(["HIIIHUUUUU POLOOSSSS CEMASSS KOO DEKK"])
        
        tkmsg.showinfo("kena skrinsut deh", kata_kata)
        
    def btn_score_clicked(self, event):
        # lengkapi button ini dengan aturan Anda sendiri!
        nama1 = self.nama1.get()
        nama2 = self.nama2.get()
        
        score = random.randint(0, 101)
        
        tkmsg.showinfo("Persentase Berjodoh", message=str(score)+" %")
    
    def create_widgets(self):
        self.frame_atas = tk.Frame(self)
        
        self.lbl_nama1 = tk.Label(self.frame_atas, \
                                  text="Nama 1")
        self.lbl_nama2 = tk.Label(self.frame_atas, \
                                  text="Nama 2")
                                  
        self.nama1 = tk.StringVar()
        self.nama2 = tk.StringVar()
        
        self.ent_nama1 = tk.Entry(self.frame_atas, \
                                  textvariable=self.nama1)
        self.ent_nama2 = tk.Entry(self.frame_atas, \
                                  textvariable=self.nama2)
        
        self.btn_score = tk.Button(self, \
                                   text = "Hitung Skor Berjodoh!", \
                                   width = 20)
        
        self.btn_nightmode = tk.Button(self, \
                                   text = "klik Untuk Mode Malam", \
                                   width = 20)
        
        # mendaftakan event handler self.btn_score_clicked ke button
        self.btn_score.bind("<Button-1>", self.btn_score_clicked)
        self.btn_nightmode.bind("<Button-1>", self.btn_nightmode_clicked)
        
        self.frame_atas.pack()
        self.btn_score.pack()
        self.btn_nightmode.pack()
        
        self.lbl_nama1.grid(row=0, column=0, sticky=tk.E)
        self.lbl_nama2.grid(row=1, column=0, sticky=tk.E)
        self.ent_nama1.grid(row=0, column=1)
        self.ent_nama2.grid(row=1, column=1)
        
myapp = MyApp()
myapp.master.title("Meteran Berjodoh")
myapp.master.geometry("300x100")
myapp.master.mainloop()
