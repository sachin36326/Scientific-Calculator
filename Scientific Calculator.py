import tkinter as tk
from tkinter import ttk, messagebox
import math
import re

class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Scientific Calculator")
        self.root.geometry("500x700")
        self.root.configure(bg='#1e1e2e')
        
        # Variables
        self.expression = ""
        self.result_var = tk.StringVar()
        self.history = []
        self.memory = 0
        
        # Color scheme
        self.bg_color = '#1e1e2e'
        self.button_bg = '#313244'
        self.button_fg = '#cdd6f4'
        self.special_bg = '#cba6f7'
        self.equal_bg = '#a6e3a1'
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Display
        display_frame = tk.Frame(main_frame, bg=self.bg_color)
        display_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(display_frame, text="Advanced Calculator", 
                font=('Arial', 14, 'bold'), fg='#89b4fa', bg=self.bg_color).pack()
        
        # Expression display
        self.expression_display = tk.Label(display_frame, text="", 
                                          font=('Consolas', 12), 
                                          fg='#a6adc8', bg=self.bg_color,
                                          anchor='e')
        self.expression_display.pack(fill='x')
        
        # Result display
        result_entry = tk.Entry(display_frame, textvariable=self.result_var,
                               font=('Consolas', 24, 'bold'), 
                               bg='#181825', fg='#cdd6f4',
                               bd=0, justify='right', state='readonly')
        result_entry.pack(fill='x', pady=(5, 0))
        
        # History display
        history_frame = tk.Frame(main_frame, bg=self.bg_color, height=100)
        history_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(history_frame, text="History:", 
                font=('Arial', 10), fg='#74c7ec', bg=self.bg_color).pack(anchor='w')
        
        self.history_text = tk.Text(history_frame, height=4, font=('Consolas', 9),
                                   bg='#181825', fg='#a6adc8', bd=0)
        self.history_text.pack(fill='x')
        
        # Button frames
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(expand=True, fill='both')
        
        # Scientific functions
        sci_buttons = [
            ['sin', 'cos', 'tan', 'π', 'e'],
            ['sin⁻¹', 'cos⁻¹', 'tan⁻¹', 'log', 'ln'],
            ['x²', 'x³', '√', '∛', 'xʸ'],
            ['(', ')', 'n!', 'abs', 'mod']
        ]
        
        for row in sci_buttons:
            frame = tk.Frame(button_frame, bg=self.bg_color)
            frame.pack(fill='x', pady=2)
            for text in row:
                btn = tk.Button(frame, text=text, font=('Arial', 10, 'bold'),
                               bg=self.button_bg, fg=self.button_fg,
                               activebackground='#45475a',
                               command=lambda t=text: self.scientific_function(t))
                btn.pack(side='left', expand=True, fill='both', padx=1)
        
        # Standard calculator buttons
        standard_buttons = [
            ['MC', 'MR', 'M+', 'M-', 'MS', 'C', 'CE'],
            ['7', '8', '9', '/', '√', 'Del'],
            ['4', '5', '6', '*', '%', '1/x'],
            ['1', '2', '3', '-', '(', ')'],
            ['0', '.', '=', '+', 'Ans', '±']
        ]
        
        for row in standard_buttons:
            frame = tk.Frame(button_frame, bg=self.bg_color)
            frame.pack(fill='x', pady=2)
            for text in row:
                if text == '=':
                    btn_bg = self.equal_bg
                    btn_fg = '#1e1e2e'
                elif text in ['C', 'CE', 'Del']:
                    btn_bg = '#f38ba8'
                    btn_fg = '#1e1e2e'
                elif text in ['MC', 'MR', 'M+', 'M-', 'MS']:
                    btn_bg = '#89b4fa'
                    btn_fg = '#1e1e2e'
                else:
                    btn_bg = self.button_bg
                    btn_fg = self.button_fg
                
                btn = tk.Button(frame, text=text, font=('Arial', 12, 'bold'),
                               bg=btn_bg, fg=btn_fg,
                               activebackground='#45475a',
                               command=lambda t=text: self.button_click(t))
                btn.pack(side='left', expand=True, fill='both', padx=1)
        
        # Keyboard bindings
        self.root.bind('<Key>', self.key_press)
        
    def button_click(self, text):
        if text == '=':
            self.calculate()
        elif text == 'C':
            self.expression = ""
            self.result_var.set("")
        elif text == 'CE':
            self.result_var.set("")
        elif text == 'Del':
            current = self.result_var.get()
            self.result_var.set(current[:-1])
        elif text == '±':
            current = self.result_var.get()
            if current and current != "Error":
                if current.startswith('-'):
                    self.result_var.set(current[1:])
                else:
                    self.result_var.set('-' + current)
        elif text == '1/x':
            current = self.result_var.get()
            if current and current != "Error":
                try:
                    result = 1 / float(current)
                    self.result_var.set(str(result))
                except:
                    self.result_var.set("Error")
        elif text == 'Ans':
            if self.history:
                last_result = self.history[-1].split('=')[-1].strip()
                self.result_var.set(last_result)
        elif text in ['MC', 'MR', 'M+', 'M-', 'MS']:
            self.memory_operation(text)
        else:
            current = self.result_var.get()
            if current == "Error":
                self.result_var.set(text)
            else:
                self.result_var.set(current + text)
    
    def scientific_function(self, func):
        current = self.result_var.get()
        
        try:
            if current:
                value = float(current)
            else:
                value = 0
            
            if func == 'sin':
                result = math.sin(math.radians(value))
            elif func == 'cos':
                result = math.cos(math.radians(value))
            elif func == 'tan':
                result = math.tan(math.radians(value))
            elif func == 'sin⁻¹':
                result = math.degrees(math.asin(value))
            elif func == 'cos⁻¹':
                result = math.degrees(math.acos(value))
            elif func == 'tan⁻¹':
                result = math.degrees(math.atan(value))
            elif func == 'log':
                result = math.log10(value)
            elif func == 'ln':
                result = math.log(value)
            elif func == 'x²':
                result = value ** 2
            elif func == 'x³':
                result = value ** 3
            elif func == '√':
                result = math.sqrt(value)
            elif func == '∛':
                result = value ** (1/3)
            elif func == 'π':
                result = math.pi
                self.result_var.set(str(result))
                return
            elif func == 'e':
                result = math.e
                self.result_var.set(str(result))
                return
            elif func == 'n!':
                result = math.factorial(int(value))
            elif func == 'abs':
                result = abs(value)
            elif func == 'mod':
                self.result_var.set(current + '%')
                return
            elif func == '(':
                self.result_var.set(current + '(')
                return
            elif func == ')':
                self.result_var.set(current + ')')
                return
            
            self.result_var.set(str(round(result, 10)))
            
        except Exception as e:
            self.result_var.set("Error")
    
    def memory_operation(self, op):
        try:
            current = float(self.result_var.get() or 0)
            
            if op == 'MC':
                self.memory = 0
            elif op == 'MR':
                self.result_var.set(str(self.memory))
            elif op == 'M+':
                self.memory += current
            elif op == 'M-':
                self.memory -= current
            elif op == 'MS':
                self.memory = current
                
        except:
            pass
    
    def calculate(self):
        try:
            expression = self.result_var.get()
            
            # Replace symbols
            expression = expression.replace('×', '*').replace('÷', '/')
            expression = expression.replace('π', str(math.pi)).replace('e', str(math.e))
            
            # Handle power
            expression = expression.replace('^', '**')
            
            # Handle percentage
            if '%' in expression:
                parts = expression.split('%')
                if len(parts) == 2:
                    value = float(parts[0])
                    percent = float(parts[1]) if parts[1] else 100
                    expression = str(value * percent / 100)
            
            # Evaluate safely
            result = eval(expression, {"__builtins__": {}}, 
                         {"sin": math.sin, "cos": math.cos, "tan": math.tan,
                          "sqrt": math.sqrt, "log": math.log, "log10": math.log10,
                          "pi": math.pi, "e": math.e, "abs": abs,
                          "radians": math.radians, "degrees": math.degrees})
            
            if isinstance(result, (int, float)):
                formatted_result = round(result, 10)
                if formatted_result == int(formatted_result):
                    formatted_result = int(formatted_result)
                
                self.history.append(f"{expression} = {formatted_result}")
                self.update_history()
                self.expression_display.config(text=expression)
                self.result_var.set(str(formatted_result))
            else:
                self.result_var.set("Error")
                
        except Exception as e:
            self.result_var.set("Error")
    
    def update_history(self):
        self.history_text.delete(1.0, tk.END)
        for item in self.history[-4:]:  # Show last 4 items
            self.history_text.insert(tk.END, item + '\n')
    
    def key_press(self, event):
        key = event.char
        
        if key.isdigit() or key in '+-*/.()':
            self.button_click(key)
        elif key == '\r':  # Enter key
            self.calculate()
        elif key == '\x08':  # Backspace
            self.button_click('Del')
        elif key == '\x1b':  # Escape
            self.button_click('C')

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedCalculator(root)
    root.mainloop()
