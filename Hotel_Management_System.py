import tkinter as tk
from tkinter import ttk, messagebox
import pymysql

# ---------------- DB ----------------
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="1234",
    database="hotel_db",
    charset="utf8"
)
cursor = conn.cursor()

current_role = "Reception"

# ---------------- SAFE QUERY ----------------
def run_query(q, val=None, fetch=False):
    try:
        cursor.execute(q, val or ())
        conn.commit()
        return cursor.fetchall() if fetch else True
    except Exception as e:
        messagebox.showerror("DB Error", str(e))
        return None

# ---------------- ROOT ----------------
root = tk.Tk()
root.title("Hotel Management System")
root.geometry("1200x700")
root.configure(bg="#ecf0f1")

style = ttk.Style()
style.configure("Treeview", font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

# ---------------- LAYOUT ----------------
sidebar = tk.Frame(root, bg="#2c3e50", width=230)
sidebar.pack(side="left", fill="y")

main = tk.Frame(root, bg="#ecf0f1")
main.pack(side="right", expand=True, fill="both")

def clear():
    for w in main.winfo_children():
        w.destroy()

def card(parent, title):
    return tk.LabelFrame(parent, text=title, bg="white", padx=15, pady=10)

def btn(parent, text, cmd, color="#3498db"):
    return tk.Button(parent, text=text, command=cmd,
                     bg=color, fg="white",
                     font=("Segoe UI", 10, "bold"),
                     bd=0, padx=10, pady=5)

def sbtn(text, cmd):
    return tk.Button(sidebar, text=text, command=cmd,
                     bg="#34495e", fg="white",
                     font=("Segoe UI", 11, "bold"),
                     bd=0, width=20, height=2)

def title(t):
    tk.Label(main, text=t, font=("Segoe UI", 22, "bold"),
             bg="#ecf0f1").pack(pady=10)

# ---------------- LOGIN ----------------
def login():
    clear()
    title("Login")

    frame = tk.Frame(main, bg="white", padx=20, pady=20)
    frame.pack(pady=20)

    role = tk.StringVar(value="Reception")
    ttk.Combobox(frame, textvariable=role,
                 values=["Admin", "Reception"]).pack()

    btn(frame, "Enter", lambda: set_role(role.get()), "#27ae60").pack(pady=10)

def set_role(r):
    global current_role
    current_role = r
    dashboard()

# ---------------- DASHBOARD ----------------
def dashboard():
    for w in sidebar.winfo_children():
        w.destroy()

    tk.Label(sidebar, text=current_role+" Panel",
             bg="#2c3e50", fg="white",
             font=("Segoe UI", 14, "bold")).pack(pady=15)

    sbtn("Customer", customer_tab).pack(pady=5)
    sbtn("Room", room_tab).pack(pady=5)

    if current_role == "Admin":
        sbtn("Staff", staff_tab).pack(pady=5)
        sbtn("Payments", payments_tab).pack(pady=5)

    clear()
    title("Dashboard")

# ---------------- CUSTOMER ----------------
def customer_tab():
    clear()
    title("Customers")

    c = card(main, "Add Customer")
    c.pack(padx=20, pady=10)

    tk.Label(c, text="ID", bg="white").grid(row=0,column=0)
    cid=tk.Entry(c); cid.grid(row=0,column=1)

    tk.Label(c, text="Name", bg="white").grid(row=1,column=0)
    name=tk.Entry(c); name.grid(row=1,column=1)

    tk.Label(c, text="Phone", bg="white").grid(row=2,column=0)
    phone=tk.Entry(c); phone.grid(row=2,column=1)

    def add():
        run_query("INSERT INTO Customer VALUES (%s,%s,%s,NULL)",
                  (cid.get(), name.get(), phone.get()))
        load()

    btn(c,"Add",add,"#27ae60").grid(row=3,column=0,columnspan=2,pady=5)

    tree=ttk.Treeview(main,columns=("ID","Name","Phone","Room"),show="headings")
    for col in ("ID","Name","Phone","Room"):
        tree.heading(col,text=col)
    tree.pack(fill="both",expand=True,padx=20)

    def load():
        tree.delete(*tree.get_children())
        for r in run_query("SELECT * FROM Customer",fetch=True):
            tree.insert("",tk.END,values=r)

    load()

    def delete():
        sel=tree.selection()
        if not sel:return
        cid_val=tree.item(sel[0])['values'][0]

        conn.begin()
        cursor.execute("DELETE FROM Payment WHERE booking_id IN (SELECT booking_id FROM Booking WHERE customer_id=%s)",(cid_val,))
        cursor.execute("DELETE FROM Booking WHERE customer_id=%s",(cid_val,))
        cursor.execute("DELETE FROM Customer WHERE id=%s",(cid_val,))
        conn.commit()
        load()

    btn(main,"Delete Selected",delete,"#e74c3c").pack(pady=5)

# ---------------- ROOM ----------------
def room_tab():
    clear()
    title("Rooms")

    container = tk.Frame(main, bg="#ecf0f1")
    container.pack(padx=20, pady=10)

    # ADD ROOM
    if current_role=="Admin":
        add_card = card(container,"Add Room")
        add_card.grid(row=0,column=0,padx=10)

        tk.Label(add_card,text="Room ID",bg="white").grid(row=0,column=0)
        rid_add=tk.Entry(add_card); rid_add.grid(row=0,column=1)

        tk.Label(add_card,text="Type",bg="white").grid(row=1,column=0)
        typ=tk.Entry(add_card); typ.grid(row=1,column=1)

        tk.Label(add_card,text="Price",bg="white").grid(row=2,column=0)
        price=tk.Entry(add_card); price.grid(row=2,column=1)

        btn(add_card,"Add",
            lambda: run_query("INSERT INTO Room VALUES (%s,%s,%s,'Available')",
                              (rid_add.get(),typ.get(),price.get())) or room_tab(),
            "#27ae60").grid(row=3,column=0,columnspan=2,pady=5)

    # UPDATE STATUS
    update_card = card(container,"Update Status")
    update_card.grid(row=0,column=1,padx=10)

    tk.Label(update_card,text="Room ID",bg="white").grid(row=0,column=0)
    rid_up=tk.Entry(update_card); rid_up.grid(row=0,column=1)

    tk.Label(update_card,text="Status",bg="white").grid(row=1,column=0)
    status=ttk.Combobox(update_card,values=["Available","Booked"])
    status.grid(row=1,column=1)

    btn(update_card,"Update",
        lambda: run_query("UPDATE Room SET status=%s WHERE room_id=%s",
                          (status.get(),rid_up.get())) or room_tab()).grid(row=2,column=0,columnspan=2)

    # DELETE ROOM
    if current_role=="Admin":
        del_card=card(container,"Delete Room")
        del_card.grid(row=0,column=2,padx=10)

        tk.Label(del_card,text="Room ID",bg="white").grid(row=0,column=0)
        rid_del=tk.Entry(del_card); rid_del.grid(row=0,column=1)

        btn(del_card,"Delete",
            lambda: run_query("DELETE FROM Room WHERE room_id=%s",(rid_del.get(),)) or room_tab(),
            "#e74c3c").grid(row=1,column=0,columnspan=2)

    # BOOK ROOM
    if current_role=="Reception":
        book_card=card(container,"Book Room")
        book_card.grid(row=1,column=0,columnspan=2,pady=10)

        tk.Label(book_card,text="Customer ID",bg="white").grid(row=0,column=0)
        cid=tk.Entry(book_card); cid.grid(row=0,column=1)

        tk.Label(book_card,text="Room ID",bg="white").grid(row=1,column=0)
        rid=tk.Entry(book_card); rid.grid(row=1,column=1)

        def book():
            room=run_query("SELECT status,price FROM Room WHERE room_id=%s",(rid.get(),),True)
            if not room:
                messagebox.showerror("Error","Room not found");return
            if room[0][0]!="Available":
                messagebox.showerror("Error","Not available");return

            price_val=room[0][1]

            pay=tk.Toplevel(root)
            tk.Label(pay,text=f"Room ₹{price_val}").pack()
            extra=tk.Entry(pay);extra.pack();extra.insert(0,"0")

            def confirm():
                total=int(price_val)+int(extra.get())
                conn.begin()
                cursor.execute("INSERT INTO Booking (customer_id,room_id) VALUES (%s,%s)",
                               (cid.get(),rid.get()))
                bid=cursor.lastrowid
                cursor.execute("UPDATE Room SET status='Booked' WHERE room_id=%s",(rid.get(),))
                cursor.execute("UPDATE Customer SET room_id=%s WHERE id=%s",(rid.get(),cid.get()))
                cursor.execute("INSERT INTO Payment VALUES(NULL,%s,%s)",(bid,total))
                conn.commit()
                pay.destroy()
                room_tab()

            tk.Button(pay,text="Confirm Payment",command=confirm).pack()

        btn(book_card,"Book",book,"#2980b9").grid(row=2,column=0,columnspan=2)

    # TABLE
    tree=ttk.Treeview(main,columns=("ID","Type","Price","Status"),show="headings")
    for c in ("ID","Type","Price","Status"):
        tree.heading(c,text=c)
    tree.pack(fill="both",expand=True,padx=20,pady=10)

    for r in run_query("SELECT * FROM Room",fetch=True):
        tree.insert("",tk.END,values=r)

# ---------------- STAFF ----------------
def staff_tab():
    clear()
    title("Staff")

    c=card(main,"Manage Staff")
    c.pack(padx=20,pady=10)

    tk.Label(c,text="Name",bg="white").grid(row=0,column=0)
    name=tk.Entry(c); name.grid(row=0,column=1)

    tk.Label(c,text="Role",bg="white").grid(row=1,column=0)
    role=tk.Entry(c); role.grid(row=1,column=1)

    tk.Label(c,text="Salary",bg="white").grid(row=2,column=0)
    sal=tk.Entry(c); sal.grid(row=2,column=1)

    tree=ttk.Treeview(main,columns=("ID","Name","Role","Salary"),show="headings")
    for col in ("ID","Name","Role","Salary"):
        tree.heading(col,text=col)
    tree.pack(fill="both",expand=True,padx=20)

    def load():
        tree.delete(*tree.get_children())
        for r in run_query("SELECT * FROM Staff",fetch=True):
            tree.insert("",tk.END,values=r)

    load()

    selected={"id":None}

    def load_sel():
        sel=tree.selection()
        if not sel:return
        data=tree.item(sel[0])['values']
        selected["id"]=data[0]
        name.delete(0,tk.END);name.insert(0,data[1])
        role.delete(0,tk.END);role.insert(0,data[2])
        sal.delete(0,tk.END);sal.insert(0,data[3])

    def update():
        if not selected["id"]:return
        run_query("UPDATE Staff SET name=%s,role=%s,salary=%s WHERE staff_id=%s",
                  (name.get(),role.get(),sal.get(),selected["id"]))
        load()

    def delete():
        sel=tree.selection()
        if not sel:return
        run_query("DELETE FROM Staff WHERE staff_id=%s",
                  (tree.item(sel[0])['values'][0],))
        load()

    btn(c,"Add",lambda: run_query("INSERT INTO Staff(name,role,salary) VALUES(%s,%s,%s)",
                                 (name.get(),role.get(),sal.get())) or load()).grid(row=3,column=0)
    btn(c,"Load",load_sel).grid(row=3,column=1)
    btn(c,"Update",update).grid(row=3,column=2)
    btn(c,"Delete",delete,"#e74c3c").grid(row=3,column=3)

# ---------------- PAYMENTS ----------------
def payments_tab():
    clear()
    title("Payments")

    tree=ttk.Treeview(main,columns=("ID","Customer","Amount"),show="headings")
    for c in ("ID","Customer","Amount"):
        tree.heading(c,text=c)
    tree.pack(fill="both",expand=True,padx=20)

    total=0
    for r in run_query("""
    SELECT p.payment_id, c.name, p.amount
    FROM Payment p
    JOIN Booking b ON p.booking_id=b.booking_id
    JOIN Customer c ON b.customer_id=c.id
    """,fetch=True):
        total+=r[2]
        tree.insert("",tk.END,values=r)

    tk.Label(main,text=f"Total ₹{total}",
             font=("Segoe UI",16,"bold"),
             bg="#ecf0f1").pack(pady=10)

# ---------------- START ----------------
login()
root.mainloop()
