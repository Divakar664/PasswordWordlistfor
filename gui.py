import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
from .password_analyzer import PasswordAnalyzer
from .wordlist_generator import WordlistGenerator


class PasswordToolGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Analyzer & Wordlist Generator")
        self.root.geometry("900x700")
        
        self.analyzer = PasswordAnalyzer()
        self.generator = WordlistGenerator()
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create the main GUI widgets."""
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        analyzer_frame = ttk.Frame(notebook)
        generator_frame = ttk.Frame(notebook)
        
        notebook.add(analyzer_frame, text='Password Analyzer')
        notebook.add(generator_frame, text='Wordlist Generator')
        
        self.create_analyzer_tab(analyzer_frame)
        self.create_generator_tab(generator_frame)
    
    def create_analyzer_tab(self, parent):
        """Create the password analyzer tab."""
        main_frame = ttk.Frame(parent, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        ttk.Label(main_frame, text="Password Strength Analyzer", font=('Arial', 16, 'bold')).pack(pady=10)
        
        input_frame = ttk.LabelFrame(main_frame, text="Input", padding="10")
        input_frame.pack(fill='x', pady=5)
        
        ttk.Label(input_frame, text="Password to Analyze:").pack(anchor='w')
        self.password_entry = ttk.Entry(input_frame, width=50, show='*')
        self.password_entry.pack(fill='x', pady=5)
        
        show_password_var = tk.BooleanVar()
        def toggle_password():
            self.password_entry.config(show='' if show_password_var.get() else '*')
        
        ttk.Checkbutton(input_frame, text="Show password", variable=show_password_var, 
                       command=toggle_password).pack(anchor='w')
        
        ttk.Label(input_frame, text="User Inputs (comma-separated, optional):").pack(anchor='w', pady=(10,0))
        self.user_inputs_entry = ttk.Entry(input_frame, width=50)
        self.user_inputs_entry.pack(fill='x', pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill='x', pady=10)
        
        ttk.Button(button_frame, text="Analyze Password", command=self.analyze_password).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_analyzer).pack(side='left', padx=5)
        
        result_frame = ttk.LabelFrame(main_frame, text="Analysis Results", padding="10")
        result_frame.pack(fill='both', expand=True, pady=5)
        
        self.result_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, height=20, font=('Courier', 10))
        self.result_text.pack(fill='both', expand=True)
    
    def create_generator_tab(self, parent):
        """Create the wordlist generator tab."""
        main_frame = ttk.Frame(parent, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        ttk.Label(main_frame, text="Custom Wordlist Generator", font=('Arial', 16, 'bold')).pack(pady=10)
        
        input_frame = ttk.LabelFrame(main_frame, text="User Inputs", padding="10")
        input_frame.pack(fill='x', pady=5)
        
        inputs_grid = ttk.Frame(input_frame)
        inputs_grid.pack(fill='x')
        
        ttk.Label(inputs_grid, text="Names:").grid(row=0, column=0, sticky='w', pady=2)
        self.names_entry = ttk.Entry(inputs_grid, width=60)
        self.names_entry.grid(row=0, column=1, sticky='ew', pady=2, padx=5)
        
        ttk.Label(inputs_grid, text="Dates (YYYYMMDD):").grid(row=1, column=0, sticky='w', pady=2)
        self.dates_entry = ttk.Entry(inputs_grid, width=60)
        self.dates_entry.grid(row=1, column=1, sticky='ew', pady=2, padx=5)
        
        ttk.Label(inputs_grid, text="Pet Names:").grid(row=2, column=0, sticky='w', pady=2)
        self.pets_entry = ttk.Entry(inputs_grid, width=60)
        self.pets_entry.grid(row=2, column=1, sticky='ew', pady=2, padx=5)
        
        ttk.Label(inputs_grid, text="Keywords:").grid(row=3, column=0, sticky='w', pady=2)
        self.keywords_entry = ttk.Entry(inputs_grid, width=60)
        self.keywords_entry.grid(row=3, column=1, sticky='ew', pady=2, padx=5)
        
        ttk.Label(inputs_grid, text="Places:").grid(row=4, column=0, sticky='w', pady=2)
        self.places_entry = ttk.Entry(inputs_grid, width=60)
        self.places_entry.grid(row=4, column=1, sticky='ew', pady=2, padx=5)
        
        ttk.Label(inputs_grid, text="Favorites:").grid(row=5, column=0, sticky='w', pady=2)
        self.favorites_entry = ttk.Entry(inputs_grid, width=60)
        self.favorites_entry.grid(row=5, column=1, sticky='ew', pady=2, padx=5)
        
        inputs_grid.columnconfigure(1, weight=1)
        
        ttk.Label(input_frame, text="(Separate multiple entries with commas)", 
                 font=('Arial', 9, 'italic')).pack(pady=5)
        
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill='x', pady=10)
        
        ttk.Button(button_frame, text="Generate Wordlist", command=self.generate_wordlist).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Save to File", command=self.save_wordlist).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_generator).pack(side='left', padx=5)
        
        result_frame = ttk.LabelFrame(main_frame, text="Generated Wordlist Preview", padding="10")
        result_frame.pack(fill='both', expand=True, pady=5)
        
        self.wordlist_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, height=15, font=('Courier', 9))
        self.wordlist_text.pack(fill='both', expand=True)
        
        self.stats_label = ttk.Label(result_frame, text="", font=('Arial', 9))
        self.stats_label.pack(pady=5)
        
        self.current_wordlist = []
    
    def analyze_password(self):
        """Analyze the password and display results."""
        password = self.password_entry.get()
        
        if not password:
            messagebox.showwarning("Input Error", "Please enter a password to analyze")
            return
        
        user_inputs = []
        if self.user_inputs_entry.get():
            user_inputs = [w.strip() for w in self.user_inputs_entry.get().split(',') if w.strip()]
        
        analysis = self.analyzer.analyze_password(password, user_inputs=user_inputs)
        
        report = self.analyzer.format_analysis_report(analysis)
        
        self.result_text.delete('1.0', tk.END)
        self.result_text.insert('1.0', report)
        
        score = int(analysis.get('score', 0))
        if score <= 1:
            self.result_text.tag_add("weak", "1.0", "end")
            self.result_text.tag_config("weak", foreground="red")
        elif score == 2:
            self.result_text.tag_add("fair", "1.0", "end")
            self.result_text.tag_config("fair", foreground="orange")
        else:
            self.result_text.tag_add("strong", "1.0", "end")
            self.result_text.tag_config("strong", foreground="green")
    
    def clear_analyzer(self):
        """Clear analyzer inputs and results."""
        self.password_entry.delete(0, tk.END)
        self.user_inputs_entry.delete(0, tk.END)
        self.result_text.delete('1.0', tk.END)
    
    def generate_wordlist(self):
        """Generate the custom wordlist."""
        user_inputs = {}
        
        if self.names_entry.get():
            user_inputs['names'] = self.names_entry.get()
        if self.dates_entry.get():
            user_inputs['dates'] = self.dates_entry.get()
        if self.pets_entry.get():
            user_inputs['pets'] = self.pets_entry.get()
        if self.keywords_entry.get():
            user_inputs['keywords'] = self.keywords_entry.get()
        if self.places_entry.get():
            user_inputs['places'] = self.places_entry.get()
        if self.favorites_entry.get():
            user_inputs['favorites'] = self.favorites_entry.get()
        
        if not user_inputs:
            messagebox.showwarning("Input Error", "Please provide at least one input field")
            return
        
        self.current_wordlist = self.generator.generate_custom_wordlist(user_inputs)
        
        preview = '\n'.join(self.current_wordlist[:500])
        if len(self.current_wordlist) > 500:
            preview += f"\n\n... and {len(self.current_wordlist) - 500} more entries"
        
        self.wordlist_text.delete('1.0', tk.END)
        self.wordlist_text.insert('1.0', preview)
        
        stats = self.generator.get_statistics(self.current_wordlist)
        stats_text = f"Total: {stats['total_entries']} | Unique: {stats['unique_entries']} | "
        stats_text += f"Avg Length: {stats['avg_length']} | Range: {stats['min_length']}-{stats['max_length']} chars"
        self.stats_label.config(text=stats_text)
        
        messagebox.showinfo("Success", f"Generated {len(self.current_wordlist)} wordlist entries!")
    
    def save_wordlist(self):
        """Save the wordlist to a file."""
        if not self.current_wordlist:
            messagebox.showwarning("No Wordlist", "Please generate a wordlist first")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile="custom_wordlist.txt"
        )
        
        if filename:
            success, message = self.generator.save_wordlist(self.current_wordlist, filename)
            if success:
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)
    
    def clear_generator(self):
        """Clear generator inputs and results."""
        self.names_entry.delete(0, tk.END)
        self.dates_entry.delete(0, tk.END)
        self.pets_entry.delete(0, tk.END)
        self.keywords_entry.delete(0, tk.END)
        self.places_entry.delete(0, tk.END)
        self.favorites_entry.delete(0, tk.END)
        self.wordlist_text.delete('1.0', tk.END)
        self.stats_label.config(text="")
        self.current_wordlist = []


def run_gui():
    """Run the GUI application."""
    root = tk.Tk()
    app = PasswordToolGUI(root)
    root.mainloop()


if __name__ == '__main__':
    run_gui()
