import tkinter as tk
from tkinter import ttk, messagebox, Menu
import os
import sys
from typing import Literal
import pyperclip

# Import engine
from engine import CalculatorEngine, CalculatorError

try:
    import customtkinter as ctk
    CTK_AVAILABLE = True
    print("Using CustomTkinter for modern UI")
except ImportError:
    CTK_AVAILABLE = False
    print("CustomTkinter not available, using tkinter with dark theme")

class ZCalcApp:
    """Main calculator application"""
    
    def __init__(self):
        self.engine = CalculatorEngine()
        self.angle_mode: Literal["DEG", "RAD"] = "DEG"
        self.is_dark_mode = True
        self.history = []
        self.current_expression = ""
        self.last_result = ""
        
        # Create main window
        if CTK_AVAILABLE:
            self.root = ctk.CTk()
            self._setup_ctk_theme()
        else:
            self.root = tk.Tk()
            self._setup_tk_theme()
        
        self.root.title("Z-Calc")
        self.root.geometry("400x600")
        self.root.resizable(True, True)
        
        # Set icon (if exists)
        try:
            if os.path.exists("icon.ico"):
                self.root.iconbitmap("icon.ico")
        except:
            pass
        
        # Setup UI
        self._create_menu()
        self._create_widgets()
        self._bind_keyboard()
        
        # Generate README on first run
        if not os.path.exists("README.md"):
            self._create_readme()
    
    def _setup_ctk_theme(self):
        """Setup CustomTkinter theme"""
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
    
    def _setup_tk_theme(self):
        """Setup dark theme for standard tkinter"""
        self.root.configure(bg='#0f1115')
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure dark theme
        style.configure('TFrame', background='#0f1115')
        style.configure('TLabel', background='#0f1115', foreground='white')
        style.configure('TButton', background='#2d3748', foreground='white')
        style.map('TButton', background=[('active', '#4a5568')])
    
    def _create_menu(self):
        """Create menu bar"""
        menubar = Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # View menu
        view_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Light Mode", command=lambda: self._toggle_theme(False))
        view_menu.add_command(label="Dark Mode", command=lambda: self._toggle_theme(True))
        
        # Angle menu
        angle_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Angle", menu=angle_menu)
        angle_menu.add_command(label="Degrees", command=lambda: self._set_angle_mode("DEG"))
        angle_menu.add_command(label="Radians", command=lambda: self._set_angle_mode("RAD"))
        
        # Help menu
        help_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)
    
    def _create_widgets(self):
        """Create main UI widgets"""
        if CTK_AVAILABLE:
            self._create_ctk_widgets()
        else:
            self._create_tk_widgets()
    
    def _create_ctk_widgets(self):
        """Create CustomTkinter widgets"""
        # Main frame
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Display frame
        display_frame = ctk.CTkFrame(self.main_frame)
        display_frame.pack(fill="x", padx=10, pady=10)
        
        # Expression display
        self.expression_var = tk.StringVar()
        self.expression_display = ctk.CTkLabel(
            display_frame, 
            textvariable=self.expression_var,
            font=("Consolas", 14),
            anchor="e"
        )
        self.expression_display.pack(fill="x", padx=5, pady=2)
        
        # Result display
        self.result_var = tk.StringVar(value="0")
        self.result_display = ctk.CTkLabel(
            display_frame,
            textvariable=self.result_var,
            font=("Consolas", 24, "bold"),
            anchor="e"
        )
        self.result_display.pack(fill="x", padx=5, pady=5)
        
        # Mode indicator
        self.mode_var = tk.StringVar(value="DEG | Basic")
        self.mode_label = ctk.CTkLabel(
            display_frame,
            textvariable=self.mode_var,
            font=("Arial", 10),
            anchor="w"
        )
        self.mode_label.pack(fill="x", padx=5, pady=2)
        
        # Notebook for different modes
        self.notebook = ctk.CTkTabview(self.main_frame)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Basic tab
        self.basic_tab = self.notebook.add("Basic")
        self._create_basic_buttons(self.basic_tab)
        
        # Scientific tab
        self.sci_tab = self.notebook.add("Scientific")
        self._create_scientific_buttons(self.sci_tab)
        
        # History tab
        self.hist_tab = self.notebook.add("History")
        self._create_history_widgets(self.hist_tab)
        
        # Watermark
        self.watermark = ctk.CTkLabel(
            self.root,
            text="made by zayynuwl",
            font=("Arial", 8),
            text_color=("gray60", "gray40")
        )
        self.watermark.place(relx=1.0, rely=1.0, anchor="se", x=-5, y=-5)
    
    def _create_tk_widgets(self):
        """Create standard tkinter widgets with dark theme"""
        # Main frame
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Display frame
        display_frame = tk.Frame(self.main_frame, bg='#1a202c', relief='ridge', bd=2)
        display_frame.pack(fill="x", padx=5, pady=5)
        
        # Expression display
        self.expression_var = tk.StringVar()
        self.expression_display = tk.Label(
            display_frame,
            textvariable=self.expression_var,
            font=("Consolas", 12),
            anchor="e",
            bg='#1a202c',
            fg='white',
            height=2
        )
        self.expression_display.pack(fill="x", padx=5, pady=2)
        
        # Result display
        self.result_var = tk.StringVar(value="0")
        self.result_display = tk.Label(
            display_frame,
            textvariable=self.result_var,
            font=("Consolas", 20, "bold"),
            anchor="e",
            bg='#1a202c',
            fg='white',
            height=2
        )
        self.result_display.pack(fill="x", padx=5, pady=5)
        
        # Mode indicator
        self.mode_var = tk.StringVar(value="DEG | Basic")
        self.mode_label = tk.Label(
            display_frame,
            textvariable=self.mode_var,
            font=("Arial", 10),
            anchor="w",
            bg='#1a202c',
            fg='gray'
        )
        self.mode_label.pack(fill="x", padx=5, pady=2)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Basic tab
        self.basic_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.basic_tab, text="Basic")
        self._create_basic_buttons(self.basic_tab)
        
        # Scientific tab
        self.sci_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.sci_tab, text="Scientific")
        self._create_scientific_buttons(self.sci_tab)
        
        # History tab
        self.hist_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.hist_tab, text="History")
        self._create_history_widgets(self.hist_tab)
        
        # Watermark
        self.watermark = tk.Label(
            self.root,
            text="made by zayynuwl",
            font=("Arial", 8),
            fg='gray',
            bg='#0f1115'
        )
        self.watermark.place(relx=1.0, rely=1.0, anchor="se", x=-5, y=-5)
    
    def _create_basic_buttons(self, parent):
        """Create basic calculator buttons"""
        if CTK_AVAILABLE:
            button_class = ctk.CTkButton
            button_kwargs = {"font": ("Arial", 16, "bold"), "height": 50}
        else:
            button_class = tk.Button
            button_kwargs = {
                "font": ("Arial", 14, "bold"), 
                "height": 2,
                "bg": "#2d3748", 
                "fg": "white",
                "relief": "ridge",
                "bd": 1
            }
        
        # Button layout
        buttons = [
            ['C', 'CE', '⌫', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '='],
            ['(', ')', '%', 'Copy']
        ]
        
        for i, row in enumerate(buttons):
            for j, btn_text in enumerate(row):
                cmd = lambda t=btn_text: self._button_click(t)
                
                btn = button_class(
                    parent,
                    text=btn_text,
                    command=cmd,
                    **button_kwargs
                )
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # Configure grid weights
        for i in range(6):
            parent.grid_rowconfigure(i, weight=1)
        for j in range(4):
            parent.grid_columnconfigure(j, weight=1)
    
    def _create_scientific_buttons(self, parent):
        """Create scientific calculator buttons"""
        if CTK_AVAILABLE:
            button_class = ctk.CTkButton
            button_kwargs = {"font": ("Arial", 12, "bold"), "height": 40}
        else:
            button_class = tk.Button
            button_kwargs = {
                "font": ("Arial", 10, "bold"),
                "height": 1,
                "bg": "#2d3748",
                "fg": "white",
                "relief": "ridge",
                "bd": 1
            }
        
        # buttons layout
        sci_buttons = [
            ['sin', 'cos', 'tan', 'π'],
            ['asin', 'acos', 'atan', 'e'],
            ['ln', 'log', '√', 'x²'],
            ['x³', 'x^y', '1/x', 'n!'],
            ['|x|', 'n√x', 'DEG/RAD', 'Clear']
        ]
        
        for i, row in enumerate(sci_buttons):
            for j, btn_text in enumerate(row):
                cmd = lambda t=btn_text: self._sci_button_click(t)
                
                btn = button_class(
                    parent,
                    text=btn_text,
                    command=cmd,
                    **button_kwargs
                )
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
        
        # Configure grid weights
        for i in range(5):
            parent.grid_rowconfigure(i, weight=1)
        for j in range(4):
            parent.grid_columnconfigure(j, weight=1)
    
    def _create_history_widgets(self, parent):
        """Create history widgets"""
        if CTK_AVAILABLE:
            self.history_text = ctk.CTkTextbox(parent, font=("Consolas", 12))
        else:
            self.history_text = tk.Text(
                parent, 
                font=("Consolas", 11),
                bg='#1a202c',
                fg='white',
                insertbackground='white'
            )
        
        self.history_text.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Clear history button
        if CTK_AVAILABLE:
            clear_btn = ctk.CTkButton(
                parent,
                text="Clear History",
                command=self._clear_history,
                font=("Arial", 12, "bold")
            )
        else:
            clear_btn = tk.Button(
                parent,
                text="Clear History",
                command=self._clear_history,
                font=("Arial", 10, "bold"),
                bg="#2d3748",
                fg="white"
            )
        
        clear_btn.pack(pady=5)
    
    def _button_click(self, btn_text: str):
        """Handle basic button clicks"""
        if btn_text == 'C':
            self._clear_all()
        elif btn_text == 'CE':
            self._clear_entry()
        elif btn_text == '⌫':
            self._backspace()
        elif btn_text == '=':
            self._calculate()
        elif btn_text == 'Copy':
            self._copy_result()
        elif btn_text == '±':
            self._toggle_sign()
        elif btn_text in '0123456789.()':
            self._append_to_expression(btn_text)
        elif btn_text in '+-×÷%':
            self._append_operator(btn_text)
    
    def _sci_button_click(self, btn_text: str):
        """Handle scientific button clicks"""
        if btn_text == 'Clear':
            self._clear_all()
        elif btn_text == 'DEG/RAD':
            self._toggle_angle_mode()
        elif btn_text == 'π':
            self._append_to_expression('π')
        elif btn_text == 'e':
            self._append_to_expression('e')
        elif btn_text in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'ln', 'log', '√', '1/x', '|x|', 'n!']:
            self._append_function(btn_text)
        elif btn_text in ['x²', 'x³']:
            self._append_to_expression(f'^{btn_text[1]}')
        elif btn_text == 'x^y':
            self._append_to_expression('^')
        elif btn_text == 'n√x':
            self._append_to_expression('root(')
    
    def _append_to_expression(self, text: str):
        """Append text to current expression"""
        self.current_expression += text
        self.expression_var.set(self.current_expression)
    
    def _append_operator(self, op: str):
        """Append operator to expression"""
        op_map = {'×': '*', '÷': '/'}
        internal_op = op_map.get(op, op)
        
        if self.current_expression and not self.current_expression[-1] in '+-*/^(':
            self.current_expression += internal_op
            self.expression_var.set(self.current_expression)
    
    def _append_function(self, func: str):
        """Append function to expression"""
        if func == 'n!':
            if self.current_expression and self.current_expression[-1].isdigit():
                self.current_expression += '!'
        else:
            self.current_expression += f'{func}('
        self.expression_var.set(self.current_expression)
    
    def _clear_all(self):
        """Clear everything"""
        self.current_expression = ""
        self.expression_var.set("")
        self.result_var.set("0")
    
    def _clear_entry(self):
        """Clear current entry"""
        self.result_var.set("0")
    
    def _backspace(self):
        """Remove last character"""
        if self.current_expression:
            self.current_expression = self.current_expression[:-1]
            self.expression_var.set(self.current_expression)
    
    def _toggle_sign(self):
        """Toggle sign of current number"""
        if self.current_expression:
            if self.current_expression.startswith('-'):
                self.current_expression = self.current_expression[1:]
            else:
                self.current_expression = '-' + self.current_expression
            self.expression_var.set(self.current_expression)
    
    def _calculate(self):
        """Perform calculation"""
        if not self.current_expression:
            return
        
        try:
            result = self.engine.evaluate(self.current_expression, angle_mode=self.angle_mode)
            self.last_result = str(result)
            self.result_var.set(self.last_result)
            
            # Add to history
            history_entry = f"{self.current_expression} = {result}"
            self.history.append(history_entry)
            self._update_history_display()
            
            self.current_expression = ""
            self.expression_var.set("")
            
        except CalculatorError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Calculation error: {str(e)}")
    
    def _copy_result(self):
        """Copy result to clipboard"""
        if self.last_result:
            try:
                pyperclip.copy(self.last_result)
                messagebox.showinfo("Copied", "Result copied to clipboard!")
            except:
                self.root.clipboard_clear()
                self.root.clipboard_append(self.last_result)
                messagebox.showinfo("Copied", "Result copied to clipboard!")
    
    def _toggle_angle_mode(self):
        """Toggle between degrees and radians"""
        self.angle_mode = "RAD" if self.angle_mode == "DEG" else "DEG"
        self._update_mode_display()
    
    def _set_angle_mode(self, mode: Literal["DEG", "RAD"]):
        """Set angle mode"""
        self.angle_mode = mode
        self._update_mode_display()
    
    def _update_mode_display(self):
        """Update mode display"""
        current_tab = self.notebook.get() if CTK_AVAILABLE else self.notebook.tab(self.notebook.select(), "text")
        self.mode_var.set(f"{self.angle_mode} | {current_tab}")
    
    def _toggle_theme(self, dark_mode: bool):
        """Toggle between light and dark theme"""
        self.is_dark_mode = dark_mode
        if CTK_AVAILABLE:
            ctk.set_appearance_mode("dark" if dark_mode else "light")
    
    def _update_history_display(self):
        """Update history display"""
        if hasattr(self, 'history_text'):
            self.history_text.delete("1.0", tk.END)
            for entry in self.history:
                self.history_text.insert(tk.END, entry + "\n")
    
    def _clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        self._update_history_display()
    
    def _bind_keyboard(self):
        """Bind keyboard shortcuts"""
        self.root.bind('<KeyPress>', self._on_key_press)
        self.root.focus_set()
    
    def _on_key_press(self, event):
        """Handle keyboard input"""
        key = event.keysym
        char = event.char
        
        if char.isdigit() or char in '.()':
            self._append_to_expression(char)
        elif char in '+-*/':
            op_map = {'*': '×', '/': '÷'}
            display_op = op_map.get(char, char)
            self._append_operator(display_op)
        elif key == 'Return' or key == 'KP_Enter':
            self._calculate()
        elif key == 'BackSpace':
            self._backspace()
        elif key == 'Escape':
            self._clear_all()
        elif char == '%':
            self._append_operator('%')
    
    def _show_about(self):
        """Show about dialog"""
        about_text = """Z-Calc v1.0
        
Modern Calculator with Scientific Functions

Features:
• Basic arithmetic operations
• Scientific functions (trig, log, etc.)
• History tracking
• Keyboard shortcuts
• Light/Dark themes

Made by zayynuwl
Licensed under MIT License"""
        
        messagebox.showinfo("About Z-Calc", about_text)
    
    def _create_readme(self):
        """Create README.md file"""
        readme_content = """# Z-Calc - Modern Python Calculator

A modern, feature-rich calculator application built with Python and GUI.

## Features

- **Basic Operations**: +, -, ×, ÷, %, parentheses
- **Scientific Functions**: sin, cos, tan, log, ln, sqrt, power, factorial
- **Modern GUI**: Dark/light themes, responsive design
- **Keyboard Support**: Full keyboard input support
- **History**: Interactive calculation history
- **Angle Modes**: Degrees and radians for trigonometry
- **Copy to Clipboard**: Easy result copying

## Installation

1. Install Python 3.10 or higher
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python main.py
```

## Keyboard Shortcuts

- **Numbers/Operators**: Direct input
- **Enter**: Calculate (=)
- **Backspace**: Delete last character
- **Escape**: Clear all
- **Ctrl+C**: Copy result (when available)

## Usage

1. **Basic Mode**: Standard calculator operations
2. **Scientific Mode**: Advanced mathematical functions
3. **History**: View and reuse previous calculations

## File Structure

- `main.py`: Main application
- `engine.py`: Calculator engine
- `tests.py`: Unit tests
- `requirements.txt`: Dependencies

## License

MIT License - Made by zayynuwl
"""
        
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(readme_content)

def main():
    """Main entry point"""
    app = ZCalcApp()
    app.root.mainloop()

if __name__ == "__main__":
    main()