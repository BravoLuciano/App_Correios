import tkinter as tk

class SemaforoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Semáforo Visual")

        self.canvas = tk.Canvas(root, width=200, height=400, bg="black")
        self.canvas.pack()

        # Criando os círculos do semáforo
        self.red = self.canvas.create_oval(50, 50, 150, 150, fill="gray")
        self.yellow = self.canvas.create_oval(50, 160, 150, 260, fill="gray")
        self.green = self.canvas.create_oval(50, 270, 150, 370, fill="gray")

        self.state = 0
        self.change_light()

    def change_light(self):
        # Apaga todas
        self.canvas.itemconfig(self.red, fill="gray")
        self.canvas.itemconfig(self.yellow, fill="gray")
        self.canvas.itemconfig(self.green, fill="gray")

        # Alterna estados
        if self.state == 0:
            self.canvas.itemconfig(self.red, fill="red")
            self.root.after(2000, self.change_light)

        elif self.state == 1:
            self.canvas.itemconfig(self.green, fill="green")
            self.root.after(2000, self.change_light)

        elif self.state == 2:
            self.canvas.itemconfig(self.yellow, fill="yellow")
            self.root.after(1000, self.change_light)

        self.state = (self.state + 1) % 3


root = tk.Tk()
app = SemaforoApp(root)
root.mainloop()