import tkinter as tk
import tkinter.font as tkFont # <-- ADD THIS LINE

# --- Color and Font Constants ---
DARK_GRAY = "#1E1E1E"
LIGHT_GRAY = "#2E2E2E"
LABEL_COLOR = "#FFFFFF"
ORANGE = "#FF9500"
ORANGE_HOVER = "#FFB040"
DARK_ORANGE = "#C07000"
DEFAULT_FONT_STYLE = ("Arial", 20)
SMALL_FONT_STYLE = ("Arial", 16)
LARGE_FONT_STYLE = ("Arial", 40, "bold")

class Calculator:
    def __init__(self):
        # --- Main Window Setup ---
        self.window = tk.Tk()
        self.window.geometry("375x667")
        self.window.resizable(False, False)
        self.window.title("Gemini Calculator")
        self.window.configure(bg=DARK_GRAY)

        # --- Display Frame ---
        self.display_frame = self.create_display_frame()
        
        # --- Expression and Result Variables ---
        self.total_expression = ""
        self.current_expression = ""
        self.display_font_size = 40 # Start with the large font size

        # --- Display Labels ---
        self.total_label, self.label = self.create_display_labels()

        # --- Button Definitions ---
        self.buttons = {
            7: (1, 0), 8: (1, 1), 9: (1, 2),
            4: (2, 0), 5: (2, 1), 6: (2, 2),
            1: (3, 0), 2: (3, 1), 3: (3, 2),
            0: (4, 1), '.': (4, 2)
        }
        self.operations = {"/": "\u00F7", "*": "\u00D7", "-": "-", "+": "+"}
        
        # --- Buttons Frame ---
        self.buttons_frame = self.create_buttons_frame()
        self.create_digit_buttons()
        self.create_operator_buttons()
        self.create_special_buttons()

    def create_display_frame(self):
        frame = tk.Frame(self.window, height=221, bg=DARK_GRAY)
        frame.pack(expand=True, fill="both")
        return frame

    def create_display_labels(self):
        total_label = tk.Label(self.display_frame, text=self.total_expression,
                               anchor=tk.E, bg=DARK_GRAY, fg=LABEL_COLOR, padx=24,
                               font=SMALL_FONT_STYLE)
        total_label.pack(expand=True, fill='both')

        label = tk.Label(self.display_frame, text=self.current_expression,
                         anchor=tk.E, bg=DARK_GRAY, fg=LABEL_COLOR, padx=24,
                         font=(LARGE_FONT_STYLE[0], self.display_font_size, LARGE_FONT_STYLE[2]))
        label.pack(expand=True, fill='both')
        return total_label, label

    def create_buttons_frame(self):
        frame = tk.Frame(self.window, bg=DARK_GRAY)
        frame.pack(expand=True, fill="both")
        for i in range(5): # 5 rows
            frame.rowconfigure(i, weight=1)
            for j in range(4): # 4 columns
                frame.columnconfigure(j, weight=1)
        return frame
        
    def add_to_expression(self, value):
        self.current_expression += str(value)
        self.update_label()

    def create_digit_buttons(self):
        for digit, grid_value in self.buttons.items():
            button = tk.Button(self.buttons_frame, text=str(digit), bg=LIGHT_GRAY,
                               fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE, borderwidth=0,
                               command=lambda x=digit: self.add_to_expression(x))
            button.grid(row=grid_value[0], column=grid_value[1], sticky=tk.NSEW, padx=1, pady=1)

    def append_operator(self, operator):
        self.current_expression += operator
        self.total_expression += self.current_expression
        self.current_expression = ""
        self.update_total_label()
        self.update_label()

    def create_operator_buttons(self):
        i = 0
        for operator, symbol in self.operations.items():
            button = tk.Button(self.buttons_frame, text=symbol, bg=ORANGE,
                               fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE, borderwidth=0,
                               activebackground=ORANGE_HOVER, activeforeground=LABEL_COLOR,
                               command=lambda x=operator: self.append_operator(x))
            button.grid(row=i, column=3, sticky=tk.NSEW, padx=1, pady=1)
            i += 1

    def clear(self):
        self.current_expression = ""
        self.total_expression = ""
        self.update_label()
        self.update_total_label()

    def create_special_buttons(self):
        # Clear Button
        clear_button = tk.Button(self.buttons_frame, text="C", bg=LIGHT_GRAY,
                                 fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE, borderwidth=0,
                                 command=self.clear)
        clear_button.grid(row=0, column=0, columnspan=2, sticky=tk.NSEW, padx=1, pady=1)

        # Equals Button
        equals_button = tk.Button(self.buttons_frame, text="=", bg=ORANGE,
                                  fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE, borderwidth=0,
                                  activebackground=ORANGE_HOVER, activeforeground=LABEL_COLOR,
                                  command=self.evaluate)
        equals_button.grid(row=4, column=3, sticky=tk.NSEW, padx=1, pady=1)
        
        # Zero Button (larger)
        zero_button = tk.Button(self.buttons_frame, text="0", bg=LIGHT_GRAY,
                                fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE, borderwidth=0,
                                command=lambda: self.add_to_expression(0))
        zero_button.grid(row=4, column=0, columnspan=1, sticky=tk.NSEW, padx=1, pady=1)

    def evaluate(self):
        self.total_expression += self.current_expression
        self.update_total_label()
        try:
            # Replace display symbols with Python operators
            expression_to_eval = self.total_expression.replace("\u00F7", "/").replace("\u00D7", "*")
            result = str(eval(expression_to_eval))
            # If result is float like 12.0, display as 12
            if result.endswith(".0"):
                result = result[:-2]
            self.current_expression = result
            self.total_expression = ""
        except Exception:
            self.current_expression = "Error"
        finally:
            self.update_label()
            
    def update_total_label(self):
        expression = self.total_expression
        for operator, symbol in self.operations.items():
            expression = expression.replace(operator, f' {symbol} ')
        self.total_label.config(text=expression)

    def update_label(self):
        # Dynamically adjust font size to fit the display
        max_width = self.display_frame.winfo_width() - 48 # Frame width minus padding
        
        # Temporarily use a large font to measure text width
        # This is the corrected line:
        font = tkFont.Font(family=LARGE_FONT_STYLE[0], size=LARGE_FONT_STYLE[1], weight='bold')
        text_width = font.measure(self.current_expression)
        
        new_font_size = self.display_font_size
        
        # Reduce font size until the text fits
        while text_width > max_width and new_font_size > 12:
            new_font_size -= 1
            font.config(size=new_font_size)
            text_width = font.measure(self.current_expression)
            
        self.label.config(text=self.current_expression, font=(LARGE_FONT_STYLE[0], new_font_size, LARGE_FONT_STYLE[2]))

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    calc = Calculator()
    calc.run()