import tkinter as tk
from tkinter import messagebox, ttk
# استدعاء الكلاسات من مجلد الـ core
from memory_manager import MemoryManager
from process import process
from memory_canvas import MemoryCanvas

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Allocation Simulator - Segmentation")
        self.root.geometry("600x700")

        self.memory_manager = None

        self.create_initialization_frame()
        self.create_allocation_frame()
        self.create_deallocation_frame()
        self.create_tables_display()

    # ================= 1. (Inputs) =================
    def create_initialization_frame(self):
        frame = tk.LabelFrame(self.root, text="1. System Initialization", padx=10, pady=10)
        frame.pack(fill="x", padx=10, pady=5)

        # Entering the total memory size as input
        tk.Label(frame, text="Total Memory Size:").grid(row=0, column=0, sticky="w")
        self.total_mem_entry = tk.Entry(frame)
        self.total_mem_entry.grid(row=0, column=1, padx=5)

        # Entering the initial holes
        tk.Label(frame, text="Initial Holes (e.g. 0:500, 600:200):").grid(row=1, column=0, sticky="w")
        self.holes_entry = tk.Entry(frame, width=30)
        self.holes_entry.grid(row=1, column=1, padx=5)

        tk.Button(frame, text="Initialize Memory", command=self.initialize_memory).grid(row=2, columnspan=2, pady=10)

    def initialize_memory(self):
        try:
            total_size = int(self.total_mem_entry.get())
            holes_input = self.holes_entry.get().split(',')
            initial_holes = []
            
            for h in holes_input:
                start, size = map(int, h.strip().split(':'))
                initial_holes.append({'start': start, 'size': size})
                
            self.memory_manager = MemoryManager(total_size, initial_holes)
            messagebox.showinfo("Success", "Memory Initialized Successfully!")
            self.update_tables_view()
        except Exception as e:
            messagebox.showerror("Error", "Invalid Input Format. Use Start:Size for holes.")

    # ================= 2. (Allocation) =================
    def create_allocation_frame(self):
        frame = tk.LabelFrame(self.root, text="2. Process Allocation", padx=10, pady=10)
        frame.pack(fill="x", padx=10, pady=5)

        # Entering the process data one by one
        tk.Label(frame, text="Process Name (e.g., P1):").grid(row=0, column=0, sticky="w")
        self.proc_name_entry = tk.Entry(frame)
        self.proc_name_entry.grid(row=0, column=1, padx=5)

        # Entering the segments' number, names and sizes.
        tk.Label(frame, text="Segments (e.g., Code:50, Data:200):").grid(row=1, column=0, sticky="w")
        self.segments_entry = tk.Entry(frame, width=30)
        self.segments_entry.grid(row=1, column=1, padx=5)

        # Choosing the Way of Allocation (First-fit or Best-fit)
        tk.Label(frame, text="Allocation Method:").grid(row=2, column=0, sticky="w")
        self.method_combo = ttk.Combobox(frame, values=["First-Fit", "Best-Fit"], state="readonly")
        self.method_combo.current(0)
        self.method_combo.grid(row=2, column=1, padx=5)

        tk.Button(frame, text="Allocate Process", command=self.allocate_process).grid(row=3, columnspan=2, pady=10)

    def allocate_process(self):
        if not self.memory_manager:
            messagebox.showerror("Error", "Initialize Memory First!")
            return

        try:
            p_name = self.proc_name_entry.get()
            seg_input = self.segments_entry.get().split(',')
            method = self.method_combo.get()
            
            segments_data = {}
            for s in seg_input:
                s_name, s_size = s.strip().split(':')
                segments_data[s_name] = int(s_size)
                
            new_process = process(p_name, segments_data)
            
            # Trying allocation and getting the output
            success, msg = self.memory_manager.allocate_process(new_process, method)
            
            if success:
                messagebox.showinfo("Success", msg)
                self.update_tables_view()
            else:
                # if allocation is failed
                messagebox.showerror("Allocation Failed", msg)
                
        except Exception as e:
            messagebox.showerror("Error", "Invalid Format. Use Name:Size for segments.")

    # ================= 3. (Deallocation) =================
    def create_deallocation_frame(self):
        frame = tk.LabelFrame(self.root, text="3. Process Deallocation", padx=10, pady=10)
        frame.pack(fill="x", padx=10, pady=5)

        # Choosing a process to deallocate to be a hole that can be merged
        tk.Label(frame, text="Process Name to Deallocate:").grid(row=0, column=0, sticky="w")
        self.dealloc_entry = tk.Entry(frame)
        self.dealloc_entry.grid(row=0, column=1, padx=5)

        tk.Button(frame, text="Deallocate", command=self.deallocate_process).grid(row=0, column=2, padx=10)

    def deallocate_process(self):
        p_name = self.dealloc_entry.get()
        success = self.memory_manager.deallocate_process(p_name)
        if success:
            messagebox.showinfo("Success", f"Process {p_name} deallocated successfully.")
            self.update_tables_view()
        else:
            messagebox.showerror("Error", "Process not found.")

    # ================= 4. (Tables Output) =================
    def create_tables_display(self):
        # Visualizing the content of the segments' tables for every process
        frame = tk.LabelFrame(self.root, text="Tables View", padx=10, pady=10)
        frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.tables_text = tk.Text(frame, height=15, state="disabled")
        self.tables_text.pack(fill="both", expand=True)
        
        # Programmed Button to draw memory layout
        tk.Button(frame, text="Draw Memory Layout", bg="lightblue", command=self.show_memory_layout).pack(pady=5)
    def update_tables_view(self):
        self.tables_text.config(state="normal")
        self.tables_text.delete(1.0, tk.END)
        
        # Updating and Visualizing the holes table
        self.tables_text.insert(tk.END, "--- Free Holes Table ---\n")
        for h in self.memory_manager.holes:
            self.tables_text.insert(tk.END, f"Start: {h['start']} | Size: {h['size']}\n")
            
        # Updating and visualizing the Allocated segments' table
        self.tables_text.insert(tk.END, "\n--- Allocated Segments Table ---\n")
        for p_name, process in self.memory_manager.processes.items():
            self.tables_text.insert(tk.END, f"Process {p_name}:\n")
            for seg in process.segments:
                self.tables_text.insert(tk.END, f"  [{seg.name}] - Base: {seg.base_address}, Size: {seg.size}\n")
                
        self.tables_text.config(state="disabled")

    def show_memory_layout(self):
        if not self.memory_manager:
            messagebox.showwarning("Warning", "Memory is not initialized yet!")
            return
            
        # creating canvas and passing the memory manager to it to draw according to its data.
        canvas = MemoryCanvas(self.memory_manager)
        canvas.draw_layout()

# Running code
if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()