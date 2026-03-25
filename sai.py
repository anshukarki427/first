import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv

def get_grade(mark):
    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"

def calculate():

    name = entry_name.get().strip()
    sid = entry_id.get().strip()
    course = entry_course.get().strip()

    if not name.replace(" ", "").isalpha():
        messagebox.showerror("Error", "Enter a valid name")
        return

    if not sid.isdigit():
        messagebox.showerror("Error", "Student ID must be numbers")
        return

    if not course.replace(" ", "").isalpha():
        messagebox.showerror("Error", "Enter a valid course name")
        return

    year_avg = []
    all_marks = []

    for y in range(3):

        marks = []

        for entry in marks_entries[y]:

            value = entry.get().strip()

            if not value.replace(".", "", 1).isdigit():
                messagebox.showerror("Error", "Enter valid marks (1-100)")
                return

            mark = float(value)

            if not 1 <= mark <= 100:
                messagebox.showerror("Error", "Marks must be between 1 and 100")
                return

            marks.append(mark)

        avg = sum(marks) / len(marks)
        year_avg.append(avg)
        all_marks.extend(marks)

    overall = sum(all_marks) / len(all_marks)

    table.insert("", "end", values=(
        sid,
        name,
        course,
        f"{year_avg[0]:.1f}%",
        get_grade(year_avg[0]),
        f"{year_avg[1]:.1f}%",
        get_grade(year_avg[1]),
        f"{year_avg[2]:.1f}%",
        get_grade(year_avg[2]),
        f"{overall:.1f}%",
        get_grade(overall)
    ))

    clear()

def clear():

    entry_name.delete(0, tk.END)
    entry_id.delete(0, tk.END)
    entry_course.delete(0, tk.END)

    for y in marks_entries:
        for e in y:
            e.delete(0, tk.END)

def delete_student():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a student to delete")
        return
    table.delete(selected)

def save_students():

    if not table.get_children():
        messagebox.showwarning("Warning", "No data to save")
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV File", "*.csv")]
    )

    if not file:
        return

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)

        headers = [
            "ID","Name","Course",
            "Year1 Avg","Grade1",
            "Year2 Avg","Grade2",
            "Year3 Avg","Grade3",
            "Overall","Final Grade"
        ]

        writer.writerow(headers)

        for row in table.get_children():
            writer.writerow(table.item(row)["values"])

    messagebox.showinfo("Saved", "Student list saved successfully")

root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("900x650")
root.configure(bg="#eef2f7")

title = ttk.Label(root,text="Student Grade Calculator",font=("Segoe UI",18,"bold"),background="#eef2f7")
title.pack(pady=10)

frame_info = ttk.LabelFrame(root,text="Student Information",padding=15)
frame_info.pack(fill="x",padx=20,pady=5)

ttk.Label(frame_info,text="Full Name").grid(row=0,column=0,sticky="w")
entry_name = ttk.Entry(frame_info,width=30)
entry_name.grid(row=0,column=1,pady=3)

ttk.Label(frame_info,text="Student ID").grid(row=1,column=0,sticky="w")
entry_id = ttk.Entry(frame_info,width=30)
entry_id.grid(row=1,column=1,pady=3)

ttk.Label(frame_info,text="Course").grid(row=2,column=0,sticky="w")
entry_course = ttk.Entry(frame_info,width=30)
entry_course.grid(row=2,column=1,pady=3)

frame_marks = ttk.LabelFrame(root,text="Marks Entry",padding=15)
frame_marks.pack(fill="x",padx=20,pady=5)

marks_entries = []

for y in range(3):

    ttk.Label(frame_marks,text=f"Year {y+1}",font=("Segoe UI",10,"bold")).grid(row=y*4,column=0,pady=(5,0))

    year_list = []

    for m in range(3):

        ttk.Label(frame_marks,text=f"Module {m+1}").grid(row=y*4+m+1,column=0,padx=20,sticky="w")

        entry = ttk.Entry(frame_marks,width=10)
        entry.grid(row=y*4+m+1,column=1)

        year_list.append(entry)

    marks_entries.append(year_list)

button_frame = tk.Frame(root,bg="#eef2f7")
button_frame.pack(pady=10)

ttk.Button(button_frame,text="Calculate Result",command=calculate).grid(row=0,column=0,padx=10)
ttk.Button(button_frame,text="Clear",command=clear).grid(row=0,column=1,padx=10)
ttk.Button(button_frame,text="Delete Student",command=delete_student).grid(row=0,column=2,padx=10)
ttk.Button(button_frame,text="Save List",command=save_students).grid(row=0,column=3,padx=10)

frame_table = ttk.LabelFrame(root,text="Student Report",padding=10)
frame_table.pack(fill="both",expand=True,padx=20,pady=10)

columns = (
"ID","Name","Course",
"Year1 Avg","G1",
"Year2 Avg","G2",
"Year3 Avg","G3",
"Overall","Grade"
)

table = ttk.Treeview(frame_table,columns=columns,show="headings")

for col in columns:
    table.heading(col,text=col)
    table.column(col,width=90,anchor="center")

table.pack(fill="both",expand=True)

root.mainloop()