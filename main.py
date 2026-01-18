# def main():
#     print("Hello from calculator!")


# if __name__ == "__main__":
#     main()


from kivymd.app import MDApp
from kivy.lang import Builder

KV = """ 
MDScreen:
    MDBoxLayout:
        orientation: "vertical"

        MDTextField:
            id: display
            text: "0"
            halign: "right"
            font_size: "49sp"
            readonly: True

        GridLayout:
            cols: 4
            spacing: "7dp"
            padding: "10dp"

            # Buttons
            Button:
                text: "AC"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.clear_display()
            Button:
                text: "%"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("%")

            Button:
                text: "⌫"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.backspace()
            Button:
                text: "÷"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("÷")

            Button:
                text: "7"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("7")
            Button:
                text: "8"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("8")
            Button:
                text: "9"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("9")
            Button:
                text: "*"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("*")
            
            Button:
                text: "4"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("4")
            Button:
                text: "5"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("5")
            Button:
                text: "6"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("6") 
            Button:
                text: "-"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("-")
            Button:
                text: "1"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("1")
            Button:
                text: "2"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("2")
            Button:
                text: "3"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("3")
            Button:
                text: "+"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("+")
            Button:
                text: "00"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("00")
                
            Button:
                text: "0"
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press("0")
            Button:
                text: "."
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.on_button_press(".")
            Button:
                text: "="
                font_size: "24sp"
                color: 1, 1, 1, 1
                on_release: app.calculate_result()
            
"""

class CalculatorApp(MDApp):
    def build(self):
        return Builder.load_string(KV)

    def on_button_press(self, value):
        display = self.root.ids.display
        if display.text == "0":
            display.text = value
        else:
            display.text += value
    
    def calculate_result(self):
        display = self.root.ids.display
        try:
            display.text = str(eval(display.text))
        except:
            display.text = "Error"

    def clear_display(self):
        self.root.ids.display.text = "0"

    def backspace(self):
        display = self.root.ids.display
        if len(display.text) > 1:
            display.text = display.text[:-1]
        else:
            display.text = "0"

if __name__ == "__main__":
    CalculatorApp().run()
   

    

