from tkinter import*
from tkinter import ttk,messagebox
import sqlite3
import os

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "ims.db")
# ---------------------------------------------------

class LowStockClass:
    def __init__(self,root):
        self.root=root
        win_w, win_h = 1000, 500
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = (screen_w - win_w) // 2
        y = (screen_h - win_h) // 2
        self.root.geometry(f"{win_w}x{win_h}+{x}+{y}")
        self.root.title("Low Stock Products")
        self.root.config(bg="white")
        self.root.resizable(False,False)
        self.root.focus_force()
        self.root.protocol("WM_DELETE_WINDOW", self.root.destroy)

        #--------------- title ---------------------
        lbl_title=Label(self.root,text="Low Stock Products (Quantity ≤ 10 or Inactive)",font=("goudy old style",20,"bold"),bg="#e53935",fg="white",bd=3,relief=RIDGE).pack(side=TOP,fill=X,padx=10,pady=20)

        btn_close=Button(self.root,text="✕",command=self.root.destroy,font=("goudy old style",13,"bold"),bg="#e53935",fg="white",cursor="hand2")
        btn_close.place(x=850,y=15,width=35,height=35)

        #------------ product table -------------
        product_frame=Frame(self.root,bd=3,relief=RIDGE)
        product_frame.place(x=10,y=100,width=980,height=380)

        scrolly=Scrollbar(product_frame,orient=VERTICAL)
        scrollx=Scrollbar(product_frame,orient=HORIZONTAL)

        self.ProductTable=ttk.Treeview(product_frame,columns=("pid","name","qty","status"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.ProductTable.xview)
        scrolly.config(command=self.ProductTable.yview)

        self.ProductTable.heading("pid",text="Product ID")
        self.ProductTable.heading("name",text="Product Name")
        self.ProductTable.heading("qty",text="Quantity")
        self.ProductTable.heading("status",text="Status")

        self.ProductTable["show"]="headings"

        self.ProductTable.column("pid",width=100)
        self.ProductTable.column("name",width=400)
        self.ProductTable.column("qty",width=100)
        self.ProductTable.column("status",width=150)

        self.ProductTable.pack(fill=BOTH,expand=1)

        self.show()

    def show(self):
        con=sqlite3.connect(database=DB_PATH)
        cur=con.cursor()
        try:
            cur.execute("SELECT pid, name, qty, status FROM product WHERE CAST(qty AS INTEGER) <= 10 OR status='Inactive' ORDER BY CAST(qty AS INTEGER)")
            rows=cur.fetchall()
            self.ProductTable.delete(*self.ProductTable.get_children())
            for row in rows:
                self.ProductTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

