
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from bll.Makecsv import Makecsv
from bll.DayData import DayData

day_num = 1
last_bad_entry = None

def save():
    global last_bad_entry
    if last_bad_entry:
        last_bad_entry.configure(style="TEntry")
        last_bad_entry = None

    bed = bed_time_entry.get()
    wakeup = wakeup_entry.get()
    caffeine = caffeine_entry.get()
    light = light_var.get()
    # analyze = analyze_var.get()
    exercise = exercise_entry.get()
    stress = stress_var.get()
    screen = screen_entry.get()
    nap = nap_entry.get()
    temp = temp_var.get()
    noise = noise_var.get()
    # chart = chart_var.get()
    # nothing = nothing_var.get()
    quality = quality_var.get()
    # duration = DayData.sleep_duration
    entry_for_error = {
        "Invalid bed time": bed_time_entry,
        "Invalid wakeup time": wakeup_entry,
        "Invalid caffeine intake": caffeine_entry,
        "Invalid exercise time": exercise_entry,
        "Invalid screen time": screen_entry,
        "Invalid daily nap": nap_entry,
    }

    try:
        daydata_obj = DayData(bed, wakeup, quality, caffeine, exercise, stress, screen, nap, noise, temp, light)
        Makecsv.make_csv(daydata_obj)
    except Exception as e:
        messagebox.showerror("Couldn't save", str(e))
        bad_entry = entry_for_error.get(str(e))
        if bad_entry:
            bad_entry.configure(style="Invalid.TEntry")
            last_bad_entry = bad_entry
        return

    clear_1()
    update_status()

    if day_num > 7:
        messagebox.showinfo("Done", "All 7 days are saved. The program will now close.")
        root.destroy()

def clear():
    global last_bad_entry
    if last_bad_entry:
        last_bad_entry.configure(style="TEntry")
        last_bad_entry = None

    name_var.set("")
    bed_var.set("")
    wakeup_var.set("")
    light_var.set("")
    caffeine_var.set("")
    analyze_var.set(False)
    exercise_var.set("")
    stress_var.set("")
    screen_var.set("")
    nap_var.set("")
    temp_var.set("")
    noise_var.set("")
    chart_var.set(False)
    nothing_var.set(False)
    quality_var.set(0)


def clear_1():
    global last_bad_entry
    if last_bad_entry:
        last_bad_entry.configure(style="TEntry")
        last_bad_entry = None

    # name_var.set("")
    bed_var.set("")
    wakeup_var.set("")
    light_var.set("")
    caffeine_var.set("")
    analyze_var.set(False)
    exercise_var.set("")
    stress_var.set("")
    screen_var.set("")
    nap_var.set("")
    temp_var.set("")
    noise_var.set("")
    chart_var.set(False)
    nothing_var.set(False)
    quality_var.set(0)

def about():
    messagebox.showinfo("About", "Sleep personalization: \n this is designed to check and analyze\n your data, so it can give advice on it")

def nothing():
    if nothing_var.get():
        analyze_var.set(False)
        chart_var.set(False)

def options():
    if analyze_var.get() or chart_var.get() or advice_var:
        nothing_var.set(False)

def update_status():
    global day_num
    day_num += 1
    if day_num <= 7:
        status_label.config(text=f"Status: Day {day_num} of 7")
    else:
        status_label.config(text="Status: Ready to analyze !?")

root = tk.Tk()
root.title("Sleep quality personalization ^^")
root.geometry("1090x760")
root.resizable(True, True)

menubar = tk.Menu(root)
qa_menu = tk.Menu(menubar, tearoff=0)
qa_menu.add_separator()
qa_menu.add_command(label="Exit", command=root.quit)
qa_menu.add_command(label="clear", command=clear)
menubar.add_cascade(label="quick actions", menu=qa_menu)

h_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="help", menu=h_menu)
h_menu.add_command(label="about", command=about)
root.config(menu=menubar)

style = ttk.Style()
style.configure("Invalid.TEntry", fieldbackground="#ffd6d6")

left_frame = ttk.Frame(root)
left_frame.grid(row=0, column=0, padx=20, pady=20, sticky="n")

right_frame = ttk.Frame(root)
right_frame.grid(row=0, column=1, padx=20, pady=20, sticky="n")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

ttk.Label(left_frame, text="Name:").grid(row=0, column=0, sticky="w", pady=15, padx=10)
name_var = tk.StringVar()
name_entry = ttk.Entry(left_frame, textvariable=name_var, width=20, font= "areal 20" )
name_entry.grid(row=0, column=1, columnspan=2, sticky="w", pady=5)
name_entry.focus()

ttk.Label(right_frame, text="wake up time:").grid(row=0, column=40, sticky="e", pady=25, padx=10)
wakeup_var = tk.StringVar()
wakeup_entry = ttk.Entry(right_frame, textvariable=wakeup_var, width=10, font= "areal 10" )
wakeup_entry.grid(row=0, column=45, columnspan=3, sticky="w", pady=15, padx=10)
wakeup_entry.focus()

ttk.Label(right_frame, text="bed time:").grid(row=1, column=40, sticky="e", pady=25, padx=10)
bed_var = tk.StringVar()
bed_time_entry = ttk.Entry(right_frame, textvariable=bed_var, width=10, font= "areal 10" )
bed_time_entry.grid(row=1, column=45, columnspan=3, sticky="w", pady=15, padx=10)
bed_time_entry.focus()

ttk.Label(left_frame, text="caffeine intake:").grid(row=1, column=0, sticky="e", pady=15, padx=10)
caffeine_var = tk.StringVar()
caffeine_entry = ttk.Entry(left_frame, textvariable=caffeine_var, width=10, font= "areal 20" )
caffeine_entry.grid(row=1, column=1, columnspan=2, sticky="w", pady=15)
caffeine_entry.focus()

result_label = ttk.Label(left_frame, text=" -the amount of cups.", font="arial 10")
result_label.grid(row=2, column=1, pady=10)

ttk.Label(left_frame, text="exercise time:").grid(row=1, column=3, sticky="e", pady=15, padx=10)
exercise_var = tk.StringVar()
exercise_entry = ttk.Entry(left_frame, textvariable=exercise_var, width=10, font= "areal 20" )
exercise_entry.grid(row=1, column=4, columnspan=2, sticky="w", pady=15)
exercise_entry.focus()

result_label = ttk.Label(left_frame, text="-you gotta put time for it ", font="arial 10")
result_label.grid(row=2, column=4, pady=10)


stress_frame = ttk.Frame(root)
stress_frame.grid(row=1,column=0,columnspan=2,sticky="ew",padx=20,pady=10)

ttk.Label(stress_frame, text="the stress level:").grid(row=1, column=0, sticky="w", pady=10, padx=50)
stress_var = tk.StringVar(value="")
r1 = ttk.Radiobutton(stress_frame, text="1", variable=stress_var, value="1")
r2 = ttk.Radiobutton(stress_frame, text="2", variable=stress_var, value="2")
r3 = ttk.Radiobutton(stress_frame, text="3", variable=stress_var, value="3")
r4 = ttk.Radiobutton(stress_frame, text="4", variable=stress_var, value="4")
r5 = ttk.Radiobutton(stress_frame, text="5", variable=stress_var, value="5")
r6 = ttk.Radiobutton(stress_frame, text="6", variable=stress_var, value="6")
r7 = ttk.Radiobutton(stress_frame, text="7", variable=stress_var, value="7")
r8 = ttk.Radiobutton(stress_frame, text="8", variable=stress_var, value="8")
r9 = ttk.Radiobutton(stress_frame, text="9", variable=stress_var, value="9")
r10 = ttk.Radiobutton(stress_frame, text="10", variable=stress_var, value="10")

r1.grid(row=1, column=1, sticky="w", padx=20)
r2.grid(row=1, column=2, sticky="w", padx=20)
r3.grid(row=1, column=3, sticky="w", padx=20)
r4.grid(row=1, column=4, sticky="w", padx=20)
r5.grid(row=1, column=5, sticky="w", padx=20)
r6.grid(row=1, column=6, sticky="w", padx=20)
r7.grid(row=1, column=7, sticky="w", padx=20)
r8.grid(row=1, column=8, sticky="w", padx=20)
r9.grid(row=1, column=9, sticky="w", padx=20)
r10.grid(row=1, column=10, sticky="w", padx=20)


left_frame = ttk.Frame(root)
left_frame.grid(row=4, column=0, padx=20, pady=20, sticky="n")

right_frame = ttk.Frame(root)
right_frame.grid(row=4, column=1, padx=20, pady=20, sticky="n")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

ttk.Label(right_frame, text="screen time:").grid(row=2, column=1, sticky="e", pady=15, padx=10)
screen_var = tk.StringVar()
screen_entry = ttk.Entry(right_frame, textvariable=screen_var, width=10, font= "areal 20" )
screen_entry.grid(row=2, column=2, columnspan=2, sticky="w", pady=15)
screen_entry.focus()

result_label = ttk.Label(right_frame, text="-i mean before bed", font="arial 10")
result_label.grid(row=3, column=3, pady=10)

ttk.Label(left_frame, text="daily nap:").grid(row=2, column=0, sticky="e", pady=15, padx=10)
nap_var = tk.StringVar()
nap_entry = ttk.Entry(left_frame, textvariable=nap_var, width=10, font= "areal 20" )
nap_entry.grid(row=2, column=1, columnspan=2, sticky="w", pady=15)
nap_entry.focus()

result_label = ttk.Label(left_frame, text=" -you slept during the day?", font="arial 10")
result_label.grid(row=3, column=2, pady=10)

bottom_frame = ttk.Frame(root)
bottom_frame.grid(row=5, column=0, columnspan=2, sticky="ew", pady=20)
bottom_frame.grid_columnconfigure(0, weight=1)
bottom_frame.grid_columnconfigure(1, weight=1)
bottom_frame.grid_columnconfigure(2, weight=1)


left = ttk.Frame(bottom_frame)
left.grid(row=0, column=0, sticky="nsew", padx=5)
middle = ttk.Frame(bottom_frame)
middle.grid(row=0, column=1, sticky="nsew", padx=5)
right = ttk.Frame(bottom_frame)
right.grid(row=0, column=2, sticky="nsew", padx=5)

ttk.Label(right, text="temperature level:").grid(row=1, column=3, sticky="w", pady=10, padx=10)
temp_var = tk.StringVar(value="")
t1 = ttk.Radiobutton(right, text="warm", variable=temp_var, value="warm")
t2 = ttk.Radiobutton(right, text="normal", variable=temp_var, value="normal")
t3 = ttk.Radiobutton(right, text="cool", variable=temp_var, value="cool")
t1.grid(row=2, column=2, sticky="w", padx=35)
t2.grid(row=2, column=3, sticky="w", padx=5)
t3.grid(row=2, column=4, sticky="w", padx=15)

ttk.Label(middle, text="noise level:").grid(row=1, column=2, sticky="w", pady=10, padx=1)
noise_var = tk.StringVar(value="")
n1 = ttk.Radiobutton(middle, text="1", variable=noise_var, value=1 )
n2 = ttk.Radiobutton(middle, text="2", variable=noise_var, value=2)
n3 = ttk.Radiobutton(middle, text="3", variable=noise_var, value=3)
n4 = ttk.Radiobutton(middle, text="4", variable=noise_var, value=4)
n5 = ttk.Radiobutton(middle, text="5", variable=noise_var, value=5)
n1.grid(row=2, column=0, sticky="w", padx=15)
n2.grid(row=2, column=1, sticky="w", padx=10)
n3.grid(row=2, column=2, sticky="w", padx=10)
n4.grid(row=2, column=3, sticky="w", padx=10)
n5.grid(row=2, column=4, sticky="w", padx=15)

ttk.Label(left, text="light level:").grid(row=1, column=3, sticky="w", pady=10, padx=20)
light_var = tk.StringVar(value="")
t1 = ttk.Radiobutton(left, text="light", variable=light_var, value="light")
t2 = ttk.Radiobutton(left, text="half-dark", variable=light_var, value="half-dark")
t3 = ttk.Radiobutton(left, text="dark", variable=light_var, value="dark")
t1.grid(row=2, column=2, sticky="w", padx=65)
t2.grid(row=2, column=3, sticky="w", padx=5)
t3.grid(row=2, column=4, sticky="w", padx=35)

ttk.Label(left, text="what services can i provide?").grid(row=4, column=2, sticky="w", pady=35, padx=31)
analyze_var = tk.BooleanVar()
chart_var = tk.BooleanVar()
nothing_var = tk.BooleanVar()
advice_var = tk.BooleanVar()
check1 = ttk.Checkbutton(left,text="Analyze the factors",variable=analyze_var,command=options)
check1.grid(row=5, column=2, columnspan=2, sticky="w", pady=6, padx= 55)
check2 = ttk.Checkbutton(left,text="Give me a chart",variable=chart_var,command=options)
check2.grid(row=6, column=2, columnspan=2, sticky="w", pady=6, padx= 55)
check3 = ttk.Checkbutton(left,text="Give me advice",variable=advice_var,command=options)
check3.grid(row=7, column=2, columnspan=2, sticky="w", pady=6, padx= 55)
check4 = ttk.Checkbutton(left,text="Nothing for now",variable=nothing_var,command=nothing)
check4.grid(row=8, column=2, columnspan=2, sticky="w", pady=6, padx= 55)

quality_frame = ttk.Frame(middle)
quality_frame.grid(row=3, column=1, columnspan=5, sticky="w", pady=(15, 0))

ttk.Label(quality_frame, text="sleep quality level:").grid(row=0, column=1, columnspan=2, sticky="w", pady=30)
quality_var = tk.IntVar(value=0)
q1 = ttk.Radiobutton(quality_frame, text="1", variable=quality_var, value="1")
q2 = ttk.Radiobutton(quality_frame, text="2", variable=quality_var, value="2")
q3 = ttk.Radiobutton(quality_frame, text="3", variable=quality_var, value="3")
q4 = ttk.Radiobutton(quality_frame, text="4", variable=quality_var, value="4")
q5 = ttk.Radiobutton(quality_frame, text="5", variable=quality_var, value="5")
q6 = ttk.Radiobutton(quality_frame, text="6", variable=quality_var, value="6")
q7 = ttk.Radiobutton(quality_frame, text="7", variable=quality_var, value="7")
q8 = ttk.Radiobutton(quality_frame, text="8", variable=quality_var, value="8")
q9 = ttk.Radiobutton(quality_frame, text="9", variable=quality_var, value="9")
q10 = ttk.Radiobutton(quality_frame, text="10", variable=quality_var, value="10")

q1.grid(row=1, column=1, sticky="w", padx=20)
q2.grid(row=1, column=2, sticky="w", padx=20)
q3.grid(row=2, column=1, sticky="w", padx=20)
q4.grid(row=2, column=2, sticky="w", padx=20)
q5.grid(row=3, column=1, sticky="w", padx=20)
q6.grid(row=3, column=2, sticky="w", padx=20)
q7.grid(row=4, column=1, sticky="w", padx=20)
q8.grid(row=4, column=2, sticky="w", padx=20)
q9.grid(row=5, column=1, sticky="w", padx=20)
q10.grid(row=5, column=2, sticky="w", padx=20)

button_frame = ttk.Frame(root)
button_frame.grid(row=5, column=1, columnspan=2, sticky="s", padx=20, pady=50)

save_btn = ttk.Button(button_frame, text="Save", command= save)
save_btn.grid(row=0, column=1, padx=5)

analyze_btn = ttk.Button(button_frame, text="Analyze")
analyze_btn.grid(row=0, column=2, padx=5)

clear_btn = ttk.Button(button_frame, text="Clear", command= clear)
clear_btn.grid(row=0, column=3, padx=5)

status_label = ttk.Label(button_frame,text=f"Status: Day {day_num} of 7",foreground="gray")
status_label.grid(row=1, column=2, sticky="w", padx=20, pady=10)

root.mainloop()