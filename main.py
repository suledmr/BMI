from tkinter import *

#window
window = Tk()
window.title("BMI Calculator")
window.config(bg='#FFCCE5')
window.geometry("300x300")

#label-weight
l_weight = Label(window, text="Enter Your Weight (kg)",bg='#FF9999')
l_weight.place(x=90, y=50)
#entry-weight
e_weight = Entry(window, width=10)
e_weight.place(x=110, y=80)
e_weight.focus()
#label-height
l_height = Label(window, text="Enter Your Height (cm)",bg='#FF9999')
l_height.place(x=90, y=110)
#entry-height
e_height = Entry(window, width=10)
e_height.place(x=110, y=150)
#label-result
l_result = Label(window, text="", bg='#FFCCE5')
l_result.place(x=150, y=240, anchor="center")

def result(bmi_value):
    if bmi_value < 16.0:
        result_text = "BMI: {:.2f} - Severely Underweight".format(bmi_value)
    elif bmi_value < 18.4:
        result_text = "BMI: {:.2f} - Underweight".format(bmi_value)
    elif bmi_value < 24.9:
        result_text = "BMI: {:.2f} - Normal".format(bmi_value)
    elif bmi_value < 29.9:
        result_text = "BMI: {:.2f} - Overweight".format(bmi_value)
    elif bmi_value < 34.9:
        result_text = "BMI: {:.2f} - Moderately Obese".format(bmi_value)
    elif bmi_value < 39.9:
        result_text = "BMI: {:.2f} - Severely Obese".format(bmi_value)
    else:
        result_text = "BMI: {:.2f} - Morbidly Obese".format(bmi_value)
    return result_text

def click_button():

    try:

        weight = float(e_weight.get())
        height = float(e_height.get())

        if weight <= 0 or height <= 0:
            l_result.config(text="Weight and height must be positive", fg='red')
            return

    except ValueError:
        l_result.config(text="Please enter valid numbers.", fg='red')
        return

    bmi = weight / ((height / 100) ** 2)
    result_text = result(bmi)
    l_result.config(text=result_text)

#button
button = Button(window, text="Calculate", command=click_button)
button.place(x=110, y=180)


window.mainloop()
