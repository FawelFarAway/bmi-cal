from tkinter import *
top=Tk()
top.geometry("300x200")

def cal_sum():
    weight=float(a.get())
    height=float(b.get())
    BMI=weight/height**2

    # Rating BMI and BMI number

    if BMI < 18:
        Result = "Underweight"
    elif BMI >= 18 and BMI < 30:
        Result = "Normal"
    elif BMI >= 30 and BMI < 35:
        Result = "Overweight"
    elif BMI >= 35:
        Result = "Obese"
    else:
        Result = "Error"

    label.config(text=f"BMI: {BMI:.2f} = {Result}")

# Create an Entry widget

Label(top, text="Enter Weight in KG...").pack()
a=Entry(top, width=35)
a.pack()

Label(top, text="Enter Height in M...").pack()
b=Entry(top, width=35)
b.pack()

label=Label(top, text="BMI:")
label.pack(pady=20)

Button(top, text="Calculate Sum", command=cal_sum).pack()
top.mainloop()
