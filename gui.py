import tkinter as tk
from tkinter import messagebox
def diagnose(symptoms):
    fever = symptoms["fever"]
    cough = symptoms["cough"]

    # Rule 1
    if fever and cough:
        return "Possible COVID-19 symptoms.", "Rule 1 fired: Fever AND Cough."

    # Rule 2
    if not fever and not cough:
        return "Unlikely to be COVID-19.", "Rule 2 fired: No Fever AND No Cough."

    # Default
    return "Symptoms are inconclusive.", "No strict rule matched."


def run_gui():

    def run_diagnosis():
        symptoms = {
            "fever": fever_var.get(),
            "cough": cough_var.get()
        }

        result, explanation = diagnose(symptoms)
        result_label.config(text=f"Diagnosis: {result}")
        clippy_box.config(text=f"Clippy says: {explanation}")

    # Main window
    root = tk.Tk()
    root.title("Simple COVID-19 Expert System")

    tk.Label(root, text="COVID-19 Diagnosis (Demo Expert System)").pack(pady=10)

    # Symptom checkboxes
    fever_var = tk.BooleanVar()
    cough_var = tk.BooleanVar()

    tk.Checkbutton(root, text="Fever", variable=fever_var).pack()
    tk.Checkbutton(root, text="Cough", variable=cough_var).pack()

    # Diagnose button
    tk.Button(root, text="Run Diagnosis", command=run_diagnosis).pack(pady=10)

    # Output labels
    result_label = tk.Label(root, text="Diagnosis: ", fg="blue")
    result_label.pack()

    # “Clippy” explanation box
    clippy_box = tk.Label(root, text="Clippy says: Waiting for input...", fg="green")
    clippy_box.pack(pady=10)

    root.mainloop()

run_gui()
