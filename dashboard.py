from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import time
import sqlite3
import os

from employee import employeeClass
from supplier import supplierClass
from category import categoryClass
from product import productClass
from sales import salesClass
from billing import billClass
from low_stock import LowStockClass

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")
BILL_DIR = os.path.join(BASE_DIR, "bill")
DB_PATH = os.path.join(BASE_DIR, "ims.db")

os.makedirs(BILL_DIR, exist_ok=True)
# ---------------------------------------------------

class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.resizable(False, False)
        self.root.config(bg="white")

        # ------------- title --------------
        self.icon_title = PhotoImage(file=os.path.join(IMAGE_DIR, "logo1.png"))
        title = Label(
            self.root,
            text="Inventory Management System",
            image=self.icon_title,
            compound=LEFT,
            font=("times new roman", 40, "bold"),
            bg="#010c48",
            fg="white",
            anchor="w",
            padx=20
        ).place(x=0, y=0, relwidth=1, height=70)

        # ------------ logout button -----------
        btn_logout = Button(
            self.root, text="Logout",
            font=("times new roman", 15, "bold"),
            bg="yellow", cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        # ------------ clock -----------------
        self.lbl_clock = Label(
            self.root,
            text="Welcome to Inventory Management System\t\t Date: DD:MM:YYYY\t\t Time: HH:MM:SS",
            font=("times new roman", 15),
            bg="#4d636d", fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # ---------------- left menu ---------------
        self.MenuLogo = Image.open(os.path.join(IMAGE_DIR, "menu_im.png"))
        self.MenuLogo = self.MenuLogo.resize((200, 200))
        self.MenuLogo = ImageTk.PhotoImage(self.MenuLogo)

        LeftMenu = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        LeftMenu.place(x=0, y=102, width=200, height=565)

        lbl_menuLogo = Label(LeftMenu, image=self.MenuLogo)
        lbl_menuLogo.pack(side=TOP, fill=X)

        lbl_menu = Label(
            LeftMenu, text="Menu",
            font=("times new roman", 20),
            bg="#009688"
        ).pack(side=TOP, fill=X)

        self.icon_side = PhotoImage(file=os.path.join(IMAGE_DIR, "side.png"))

        menu_buttons = [
            ("Employee", self.employee),
            ("Supplier", self.supplier),
            ("Category", self.category),
            ("Products", self.product),
            ("Sales", self.sales),
            ("Billing", self.billing),
            ("Exit", self.root.destroy)
        ]

        for text, command in menu_buttons:
            Button(
                LeftMenu, text=text, command=command,
                image=self.icon_side, compound=LEFT,
                padx=5, anchor="w",
                font=("times new roman", 20, "bold"),
                bg="white", bd=3, cursor="hand2"
            ).pack(side=TOP, fill=X)

        # ----------- content ----------------
        dashboard_cards = [
            ("lbl_employee", "Total Employee\n{ 0 }", 300, 120, "#33bbf9"),
            ("lbl_supplier", "Total Supplier\n{ 0 }", 650, 120, "#ff5722"),
            ("lbl_category", "Total Category\n{ 0 }", 1000, 120, "#009688"),
            ("lbl_product", "Total Product\n{ 0 }", 300, 300, "#607d8b"),
            ("lbl_sales", "Total Sales\n{ 0 }", 650, 300, "#ffc107"),
            ("lbl_low_stock", "Low in Stock\n{ 0 }", 1000, 300, "#e53935", True)  # True = clickable
        ]

        for card_data in dashboard_cards:
            attr_name, text, x, y, bg_color = card_data[:5]
            is_clickable = card_data[5] if len(card_data) > 5 else False

            label = Label(
                self.root, text=text,
                bd=5, relief=RIDGE, bg=bg_color,
                fg="white", font=("goudy old style", 20, "bold"),
                cursor="hand2" if is_clickable else ""
            )
            label.place(x=x, y=y, height=150, width=300)
            setattr(self, attr_name, label)

            if is_clickable:
                label.bind("<Button-1>", lambda e: self.low_stock())

        # ------------ footer -----------------
        lbl_footer = Label(
            self.root,
            text="IMS-Inventory Management System",
            font=("times new roman", 12),
            bg="#4d636d", fg="white"
        ).pack(side=BOTTOM, fill=X)

        self.update_content()

    # -------------- functions ----------------
    def _open_window(self, window_class):
        """Helper method to open module windows - eliminates code duplication"""
        self.new_win = Toplevel(self.root)
        self.new_obj = window_class(self.new_win)

    def employee(self):
        self._open_window(employeeClass)

    def supplier(self):
        self._open_window(supplierClass)

    def category(self):
        self._open_window(categoryClass)

    def product(self):
        self._open_window(productClass)

    def sales(self):
        self._open_window(salesClass)

    def billing(self):
        self._open_window(billClass)

    def low_stock(self):
        self._open_window(LowStockClass)


    def update_content(self):
        con = sqlite3.connect(database=DB_PATH)
        cur = con.cursor()

        try:
            cur.execute("SELECT COUNT(*) FROM product")
            self.lbl_product.config(text=f"Total Product\n[ {cur.fetchone()[0]} ]")

            cur.execute("SELECT COUNT(*) FROM category")
            self.lbl_category.config(text=f"Total Category\n[ {cur.fetchone()[0]} ]")

            cur.execute("SELECT COUNT(*) FROM employee")
            self.lbl_employee.config(text=f"Total Employee\n[ {cur.fetchone()[0]} ]")

            cur.execute("SELECT COUNT(*) FROM supplier")
            self.lbl_supplier.config(text=f"Total Supplier\n[ {cur.fetchone()[0]} ]")

            bill_count = len(os.listdir(BILL_DIR))
            self.lbl_sales.config(text=f"Total Sales\n[ {bill_count} ]")

            cur.execute("SELECT COUNT(*) FROM product WHERE CAST(qty AS INTEGER) < 10 OR status='Inactive'")
            self.lbl_low_stock.config(text=f"Low in Stock\n[ {cur.fetchone()[0]} ]")

            con.close()

            current_time = time.strftime("%H:%M:%S")
            current_date = time.strftime("%d-%m-%Y")
            self.lbl_clock.config(
                text=f"Welcome to Inventory Management System\t\t Date: {current_date}\t\t Time: {current_time}"
            )

            self.lbl_clock.after(200, self.update_content)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = IMS(root)
    root.mainloop()
