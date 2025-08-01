from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector

root = Tk()
root.geometry('900x500')
root.config(bg='#1A1A19')
root.resizable(False, False)
root.title('Employee App')

# ===== الاتصال بقاعدة البيانات =====
def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='employee_database'
    )

# ===== إعادة ترقيم الـ ID =====
def reco_id():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SET @row_number = 0;")
    cur.execute("UPDATE employee SET id = (@row_number := @row_number + 1) ORDER BY id;")
    con.commit()
    con.close()

# ===== إضافة موظف =====
def add():
    if var_name.get() == "" or var_gander.get() == "Select" or var_age.get() == "" or var_phone.get() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return
    con = get_connection()
    cur = con.cursor()
    cur.execute("INSERT INTO employee (name, gender, age, address, contact) VALUES (%s, %s, %s, %s, %s)", (
        var_name.get(),
        var_gander.get(),
        var_age.get(),
        var_address.get(),
        var_phone.get(),
    ))
    con.commit()
    con.close()
    messagebox.showinfo("Success", "Employee added successfully")
    reco_id()
    show()
    clear()

# ===== عرض البيانات =====
def show():
    con = get_connection()
    cur = con.cursor()
    try:
        cur.execute("SELECT * FROM employee")
        rows = cur.fetchall()
        employee_table.delete(*employee_table.get_children())
        for row in rows:
            employee_table.insert('', END, values=row)
    except Exception as ex:
        messagebox.showerror("Error", f"Error: {str(ex)}")
    con.close()

# ===== مسح الحقول =====
def clear():
    var_id.set("")
    var_name.set("")
    var_gander.set("Select")
    var_age.set("")
    var_address.set("")
    var_phone.set("")
    
    
    var_comb_search.set("Select")
    var_en_search.set("")
    show()

# ===== جلب البيانات =====
def get_data(ev):
    n = employee_table.focus()
    f = employee_table.item(n)
    row = f['values']
    if row:
        var_id.set(row[0])
        var_name.set(row[1])
        var_gander.set(row[2])
        var_age.set(row[3])
        var_address.set(row[4])
        var_phone.set(row[5])

# ===== تحديث الموظف =====
def update():
    if var_id.get() == "":
        messagebox.showerror("Error", "Please select a record to update")
        return
    con = get_connection()
    cur = con.cursor()
    cur.execute("UPDATE employee SET name=%s, gender=%s, age=%s, address=%s, contact=%s WHERE id=%s", (
        var_name.get(),
        var_gander.get(),
        var_age.get(),
        var_address.get(),
        var_phone.get(),
        var_id.get(),
    ))
    con.commit()
    con.close()
    messagebox.showinfo("Success", "Employee updated successfully")
    reco_id()
    show()
    clear()

# ===== حذف موظف =====
def delete():
    if var_id.get() == "":
        messagebox.showerror("Error", "Please select a record to delete")
        return
    op = messagebox.askquestion("Confirm", "Do you want to delete this employee?")
    if op == 'yes':
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM employee WHERE id=%s", (var_id.get(),))
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Employee deleted successfully")
        reco_id()
        show()
        clear()

# ===== البحث =====
def search():
    if var_comb_search.get() == "Select":
        messagebox.showerror("Error", "Please select a search field")
        return
    if var_en_search.get() == "":
        messagebox.showerror("Error", "Please enter a search keyword")
        return
    con = get_connection()
    cur = con.cursor()
    try:
        query = f"SELECT * FROM employee WHERE {var_comb_search.get()} LIKE %s"
        cur.execute(query, ('%' + var_en_search.get() + '%',))
        rows = cur.fetchall()
        employee_table.delete(*employee_table.get_children())
        if rows:
            for row in rows:
                employee_table.insert('', END, values=row)
        else:
            messagebox.showinfo("Info", "No matching results found")
    except Exception as ex:
        messagebox.showerror("Error", f"Error: {str(ex)}")
    con.close()

# ================= المتغيرات =================
var_id = StringVar()
var_name = StringVar()
var_gander = StringVar()
var_age = StringVar()
var_address = StringVar()
var_phone = StringVar()
var_en_search = StringVar()
var_comb_search = StringVar()

# ================= الواجهة =================
Label(root, text='Enter Name', bg='#1A1A19', fg='#557C56', font=('Courier', 14)).place(x=20, y=60)
Entry(root, textvariable=var_name, font=('Courier', 14), justify='center', bg='lightyellow').place(x=20, y=85, width=200, height=30)

Label(root, text='Select Gender', bg='#1A1A19', fg='#557C56', font=('Courier', 14)).place(x=20, y=120)
ttk.Combobox(root, textvariable=var_gander, font=('Courier', 14), justify='center', values=("Select", "male", "female")).place(x=20, y=150, width=200, height=30)
var_gander.set("Select")

Label(root, text='Enter Age', bg='#1A1A19', fg='#557C56', font=('Courier', 14)).place(x=20, y=180)
Entry(root, textvariable=var_age, font=('Courier', 14), justify='center', bg='lightyellow').place(x=20, y=210, width=200, height=30)

Label(root, text='Enter Address', bg='#1A1A19', fg='#557C56', font=('Courier', 14)).place(x=20, y=250)
Entry(root, textvariable=var_address, font=('Courier', 14), justify='center', bg='lightyellow').place(x=20, y=280, width=200, height=30)

Label(root, text='Enter Phone', bg='#1A1A19', fg='#557C56', font=('Courier', 14)).place(x=20, y=320)
Entry(root, textvariable=var_phone, font=('Courier', 14), justify='center', bg='lightyellow').place(x=20, y=350, width=200, height=30)

# ===== الأزرار =====
Button(root, text='Add', font=('Courier', 14, 'bold'), bg='#557C56', fg='#1A1A19', command=add).place(x=20, y=400, width=100, height=35)
Button(root, text='Update', font=('Courier', 14, 'bold'), bg='#557C56', fg='#1A1A19', command=update).place(x=130, y=400, width=100, height=35)
Button(root, text='Delete', font=('Courier', 14, 'bold'), bg='#557C56', fg='#1A1A19', command=delete).place(x=20, y=450, width=100, height=35)
Button(root, text='Clear', font=('Courier', 14, 'bold'), bg='#557C56', fg='#1A1A19', command=clear).place(x=130, y=450, width=100, height=35)

# ===== جدول البيانات =====
frame = Frame(root, bd=1, relief=RIDGE, bg='white')
frame.place(x=300, y=80, width=600, height=420)

scroolly = Scrollbar(frame, orient=VERTICAL)
scroollx = Scrollbar(frame, orient=HORIZONTAL)

employee_table = ttk.Treeview(frame, columns=("id", "name", "gender", "age", "address", "contact"),
                              yscrollcommand=scroolly.set, xscrollcommand=scroollx.set)
scroolly.pack(side=RIGHT, fill=Y)
scroollx.pack(side=BOTTOM, fill=X)
scroolly.config(command=employee_table.yview)
scroollx.config(command=employee_table.xview)

for col in ("id", "name", "gender", "age", "address", "contact"):
    employee_table.heading(col, text=col)

employee_table["show"] = "headings"

employee_table.column("id", width=50, anchor=W)
employee_table.column("name", width=100, anchor=W)
employee_table.column("gender", width=50, anchor=W)
employee_table.column("age", width=50, anchor=W)
employee_table.column("address", width=100, anchor=W)
employee_table.column("contact", width=100, anchor=W)
employee_table.pack(fill=BOTH, expand=1)
employee_table.bind("<ButtonRelease-1>", get_data)

# ===== البحث =====
Label(root, text='Search', bg='#1A1A19', fg='#557C56', font=('Courier', 14)).place(x=300, y=20)
ttk.Combobox(root, textvariable=var_comb_search, font=('Courier', 14), justify='center', values=('Select', 'name', 'contact')).place(x=370, y=20, width=150, height=30)
var_comb_search.set("Select")

Entry(root, textvariable=var_en_search, font=('Courier', 14), justify='center', bg='lightyellow').place(x=550, y=20, width=120, height=30)

Button(root, text='Search', font=('Courier', 14, 'bold'), bg='#557C56', fg='#1A1A19', command=search).place(x=730, y=20, width=120, height=35)

# ===== بدء التشغيل =====
show()
root.mainloop()
