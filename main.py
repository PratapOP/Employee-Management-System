import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

class EmployeeManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management System")
        self.root.geometry("1000x600")
        self.root.config(bg="#f0f0f0")
        
        # Initialize database
        self.create_database()
        
        # Variables
        self.emp_id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.department_var = tk.StringVar()
        self.designation_var = tk.StringVar()
        self.salary_var = tk.StringVar()
        self.search_by_var = tk.StringVar()
        self.search_txt_var = tk.StringVar()
        
        # Title
        title = tk.Label(self.root, text="Employee Management System", 
                        font=("times new roman", 30, "bold"), 
                        bg="#f0f0f0", fg="#2c3e50")
        title.pack(side=tk.TOP, fill=tk.X)
        
        # Main Frame
        main_frame = tk.Frame(self.root, bd=2, relief=tk.RIDGE, bg="white")
        main_frame.place(x=10, y=60, width=980, height=530)
        
        # Left Frame
        left_frame = tk.LabelFrame(main_frame, text="Employee Details", 
                                 font=("times new roman", 12, "bold"), 
                                 bg="white", fg="#2c3e50")
        left_frame.place(x=10, y=10, width=470, height=510)
        
        # Right Frame
        right_frame = tk.LabelFrame(main_frame, text="Employee List", 
                                  font=("times new roman", 12, "bold"), 
                                  bg="white", fg="#2c3e50")
        right_frame.place(x=490, y=10, width=480, height=510)
        
        # Left Frame Content
        # Employee ID
        lbl_emp_id = tk.Label(left_frame, text="Employee ID", 
                             font=("times new roman", 12), bg="white")
        lbl_emp_id.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        txt_emp_id = tk.Entry(left_frame, textvariable=self.emp_id_var, 
                             font=("times new roman", 12), bg="#f0f0f0")
        txt_emp_id.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        
        # Name
        lbl_name = tk.Label(left_frame, text="Name", 
                           font=("times new roman", 12), bg="white")
        lbl_name.grid(row=1, column=0, padx=10, pady=10, sticky="w")
        
        txt_name = tk.Entry(left_frame, textvariable=self.name_var, 
                           font=("times new roman", 12), bg="#f0f0f0")
        txt_name.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        
        # Email
        lbl_email = tk.Label(left_frame, text="Email", 
                            font=("times new roman", 12), bg="white")
        lbl_email.grid(row=2, column=0, padx=10, pady=10, sticky="w")
        
        txt_email = tk.Entry(left_frame, textvariable=self.email_var, 
                            font=("times new roman", 12), bg="#f0f0f0")
        txt_email.grid(row=2, column=1, padx=10, pady=10, sticky="w")
        
        # Phone
        lbl_phone = tk.Label(left_frame, text="Phone", 
                            font=("times new roman", 12), bg="white")
        lbl_phone.grid(row=3, column=0, padx=10, pady=10, sticky="w")
        
        txt_phone = tk.Entry(left_frame, textvariable=self.phone_var, 
                            font=("times new roman", 12), bg="#f0f0f0")
        txt_phone.grid(row=3, column=1, padx=10, pady=10, sticky="w")
        
        # Department
        lbl_department = tk.Label(left_frame, text="Department", 
                                font=("times new roman", 12), bg="white")
        lbl_department.grid(row=4, column=0, padx=10, pady=10, sticky="w")
        
        combo_department = ttk.Combobox(left_frame, textvariable=self.department_var, 
                                      font=("times new roman", 12), 
                                      state="readonly")
        combo_department["values"] = ("HR", "IT", "Finance", "Marketing", "Operations", "Sales")
        combo_department.grid(row=4, column=1, padx=10, pady=10, sticky="w")
        combo_department.current(0)
        
        # Designation
        lbl_designation = tk.Label(left_frame, text="Designation", 
                                 font=("times new roman", 12), bg="white")
        lbl_designation.grid(row=5, column=0, padx=10, pady=10, sticky="w")
        
        txt_designation = tk.Entry(left_frame, textvariable=self.designation_var, 
                                 font=("times new roman", 12), bg="#f0f0f0")
        txt_designation.grid(row=5, column=1, padx=10, pady=10, sticky="w")
        
        # Salary
        lbl_salary = tk.Label(left_frame, text="Salary", 
                             font=("times new roman", 12), bg="white")
        lbl_salary.grid(row=6, column=0, padx=10, pady=10, sticky="w")
        
        txt_salary = tk.Entry(left_frame, textvariable=self.salary_var, 
                             font=("times new roman", 12), bg="#f0f0f0")
        txt_salary.grid(row=6, column=1, padx=10, pady=10, sticky="w")
        
        # Button Frame
        btn_frame = tk.Frame(left_frame, bd=2, relief=tk.RIDGE, bg="white")
        btn_frame.place(x=10, y=350, width=430, height=120)
        
        # Buttons
        btn_add = tk.Button(btn_frame, text="Add", command=self.add_employee, 
                          font=("times new roman", 12, "bold"), 
                          bg="#2ecc71", fg="white", width=10)
        btn_add.grid(row=0, column=0, padx=10, pady=10)
        
        btn_update = tk.Button(btn_frame, text="Update", command=self.update_employee, 
                              font=("times new roman", 12, "bold"), 
                              bg="#3498db", fg="white", width=10)
        btn_update.grid(row=0, column=1, padx=10, pady=10)
        
        btn_delete = tk.Button(btn_frame, text="Delete", command=self.delete_employee, 
                              font=("times new roman", 12, "bold"), 
                              bg="#e74c3c", fg="white", width=10)
        btn_delete.grid(row=0, column=2, padx=10, pady=10)
        
        btn_clear = tk.Button(btn_frame, text="Clear", command=self.clear_fields, 
                             font=("times new roman", 12, "bold"), 
                             bg="#95a5a6", fg="white", width=10)
        btn_clear.grid(row=1, column=0, padx=10, pady=10)
        
        btn_exit = tk.Button(btn_frame, text="Exit", command=self.exit_app, 
                            font=("times new roman", 12, "bold"), 
                            bg="#34495e", fg="white", width=10)
        btn_exit.grid(row=1, column=2, padx=10, pady=10)
        
        # Right Frame Content
        # Search Frame
        search_frame = tk.Frame(right_frame, bd=2, relief=tk.RIDGE, bg="white")
        search_frame.place(x=10, y=10, width=460, height=70)
        
        lbl_search = tk.Label(search_frame, text="Search By", 
                             font=("times new roman", 12), bg="white")
        lbl_search.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        combo_search = ttk.Combobox(search_frame, textvariable=self.search_by_var, 
                                  font=("times new roman", 12), 
                                  state="readonly", width=10)
        combo_search["values"] = ("ID", "Name", "Department")
        combo_search.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        combo_search.current(0)
        
        txt_search = tk.Entry(search_frame, textvariable=self.search_txt_var, 
                             font=("times new roman", 12), bg="#f0f0f0", width=15)
        txt_search.grid(row=0, column=2, padx=10, pady=10, sticky="w")
        
        btn_search = tk.Button(search_frame, text="Search", command=self.search_employee, 
                              font=("times new roman", 12), 
                              bg="#3498db", fg="white", width=8)
        btn_search.grid(row=0, column=3, padx=10, pady=10)
        
        # Table Frame
        table_frame = tk.Frame(right_frame, bd=2, relief=tk.RIDGE, bg="white")
        table_frame.place(x=10, y=90, width=460, height=390)
        
        # Scrollbar
        scroll_x = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        
        # Treeview
        self.employee_table = ttk.Treeview(
            table_frame,
            columns=("id", "name", "email", "phone", "department", "designation", "salary"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )
        
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.employee_table.xview)
        scroll_y.config(command=self.employee_table.yview)
        
        self.employee_table.heading("id", text="ID")
        self.employee_table.heading("name", text="Name")
        self.employee_table.heading("email", text="Email")
        self.employee_table.heading("phone", text="Phone")
        self.employee_table.heading("department", text="Department")
        self.employee_table.heading("designation", text="Designation")
        self.employee_table.heading("salary", text="Salary")
        
        self.employee_table["show"] = "headings"
        
        self.employee_table.column("id", width=50)
        self.employee_table.column("name", width=100)
        self.employee_table.column("email", width=150)
        self.employee_table.column("phone", width=100)
        self.employee_table.column("department", width=100)
        self.employee_table.column("designation", width=100)
        self.employee_table.column("salary", width=100)
        
        self.employee_table.pack(fill=tk.BOTH, expand=1)
        self.employee_table.bind("<ButtonRelease-1>", self.get_cursor)
        
        # Load initial data
        self.fetch_data()
    
    def create_database(self):
        conn = sqlite3.connect("employee.db")
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            department TEXT,
            designation TEXT,
            salary REAL
        )
        """)
        conn.commit()
        conn.close()
    
    def add_employee(self):
        if self.name_var.get() == "" or self.department_var.get() == "":
            messagebox.showerror("Error", "All fields are required!")
        else:
            try:
                conn = sqlite3.connect("employee.db")
                cursor = conn.cursor()
                cursor.execute("""
                INSERT INTO employees (name, email, phone, department, designation, salary)
                VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    self.name_var.get(),
                    self.email_var.get(),
                    self.phone_var.get(),
                    self.department_var.get(),
                    self.designation_var.get(),
                    self.salary_var.get()
                ))
                conn.commit()
                conn.close()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Employee added successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error adding employee: {str(e)}")
    
    def fetch_data(self):
        conn = sqlite3.connect("employee.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees")
        rows = cursor.fetchall()
        if len(rows) != 0:
            self.employee_table.delete(*self.employee_table.get_children())
            for row in rows:
                self.employee_table.insert("", tk.END, values=row)
            conn.commit()
        conn.close()
    
    def get_cursor(self, event):
        cursor_row = self.employee_table.focus()
        contents = self.employee_table.item(cursor_row)
        row = contents["values"]
        if row:
            self.emp_id_var.set(row[0])
            self.name_var.set(row[1])
            self.email_var.set(row[2])
            self.phone_var.set(row[3])
            self.department_var.set(row[4])
            self.designation_var.set(row[5])
            self.salary_var.set(row[6])
    
    def update_employee(self):
        if self.emp_id_var.get() == "":
            messagebox.showerror("Error", "Select an employee to update!")
        else:
            try:
                conn = sqlite3.connect("employee.db")
                cursor = conn.cursor()
                cursor.execute("""
                UPDATE employees SET 
                name = ?, 
                email = ?, 
                phone = ?, 
                department = ?, 
                designation = ?, 
                salary = ? 
                WHERE id = ?
                """, (
                    self.name_var.get(),
                    self.email_var.get(),
                    self.phone_var.get(),
                    self.department_var.get(),
                    self.designation_var.get(),
                    self.salary_var.get(),
                    self.emp_id_var.get()
                ))
                conn.commit()
                conn.close()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Employee updated successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error updating employee: {str(e)}")
    
    def delete_employee(self):
        if self.emp_id_var.get() == "":
            messagebox.showerror("Error", "Select an employee to delete!")
        else:
            try:
                conn = sqlite3.connect("employee.db")
                cursor = conn.cursor()
                cursor.execute("DELETE FROM employees WHERE id = ?", (self.emp_id_var.get(),))
                conn.commit()
                conn.close()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Employee deleted successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Error deleting employee: {str(e)}")
    
    def clear_fields(self):
        self.emp_id_var.set("")
        self.name_var.set("")
        self.email_var.set("")
        self.phone_var.set("")
        self.department_var.set("HR")
        self.designation_var.set("")
        self.salary_var.set("")
    
    def search_employee(self):
        try:
            conn = sqlite3.connect("employee.db")
            cursor = conn.cursor()
            
            search_by = self.search_by_var.get()
            search_txt = self.search_txt_var.get()
            
            if search_by == "ID":
                cursor.execute("SELECT * FROM employees WHERE id = ?", (search_txt,))
            elif search_by == "Name":
                cursor.execute("SELECT * FROM employees WHERE name LIKE ?", (f"%{search_txt}%",))
            elif search_by == "Department":
                cursor.execute("SELECT * FROM employees WHERE department LIKE ?", (f"%{search_txt}%",))
            
            rows = cursor.fetchall()
            if len(rows) != 0:
                self.employee_table.delete(*self.employee_table.get_children())
                for row in rows:
                    self.employee_table.insert("", tk.END, values=row)
            else:
                messagebox.showinfo("Info", "No matching records found!")
            conn.commit()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error searching: {str(e)}")
    
    def exit_app(self):
        exit_confirm = messagebox.askyesno("Exit", "Are you sure you want to exit?")
        if exit_confirm:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeManagementSystem(root)
    root.mainloop()