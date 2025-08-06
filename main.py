import tkinter as tk
from tkinter import ttk, messagebox
from todoist_api_python.api import TodoistAPI
import os
from tkcalendar import DateEntry

TOKEN_FILE = os.path.expanduser("~/.todoist_token")

class TodoistApp(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.master.title("Quick Todoist")
        self.pack(padx=10, pady=10)
        self.create_widgets()

        self.api = None
        self.projects = []

        self.check_for_token()

    def create_widgets(self):
        self.token_frame = ttk.Frame(self)
        self.token_frame.pack(fill='x', expand=True)

        self.token_label = ttk.Label(self.token_frame, text="Todoist API Token:")
        self.token_label.pack(side=tk.LEFT, padx=(0, 5))

        self.token_entry = ttk.Entry(self.token_frame, width=40, show="*")
        self.token_entry.pack(side=tk.LEFT, expand=True, fill='x')

        self.login_button = ttk.Button(self.token_frame, text="Login", command=self.login)
        self.login_button.pack(side=tk.LEFT, padx=(5, 0))

        self.main_frame = ttk.Frame(self)

        self.title_label = ttk.Label(self.main_frame, text="Title:")
        self.title_entry = ttk.Entry(self.main_frame, width=50)

        self.description_label = ttk.Label(self.main_frame, text="Description:")
        self.description_entry = tk.Text(self.main_frame, height=5, width=50)

        self.project_label = ttk.Label(self.main_frame, text="Project:")
        self.project_var = tk.StringVar()
        self.project_dropdown = ttk.Combobox(self.main_frame, textvariable=self.project_var, state="readonly")

        self.due_date_label = ttk.Label(self.main_frame, text="Due Date:")
        self.due_date_entry = DateEntry(self.main_frame)

        self.create_button = ttk.Button(self.main_frame, text="Create Task", command=self.create_task)
        self.logout_button = ttk.Button(self.main_frame, text="Logout", command=self.logout)

    def check_for_token(self):
        if os.path.exists(TOKEN_FILE):
            with open(TOKEN_FILE, 'r') as f:
                token = f.read().strip()
                if token:
                    self.token_entry.insert(0, token)
                    self.login()

    def login(self):
        token = self.token_entry.get()
        if not token:
            messagebox.showerror("Error", "Please enter your Todoist API token.")
            return

        self.api = TodoistAPI(token)
        try:
            projects_data = list(self.api.get_projects())
            if projects_data and isinstance(projects_data[0], list):
                self.projects = projects_data[0]
            else:
                self.projects = projects_data
            
            with open(TOKEN_FILE, 'w') as f:
                f.write(token)
            
            self.show_main_view()
        except Exception as e:
            messagebox.showerror("Login Error", f"Failed to connect to Todoist. Please check your API token and internet connection.\n\nDetails: {e}")

    def show_main_view(self):
        self.token_frame.pack_forget()
        self.main_frame.pack(fill='x', expand=True, pady=10)

        self.title_label.pack(pady=(0,5))
        self.title_entry.pack(fill='x', pady=(0,10))
        self.description_label.pack(pady=(0,5))
        self.description_entry.pack(fill='x', pady=(0,10))
        self.project_label.pack(pady=(0,5))
        self.project_dropdown.pack(fill='x', pady=(0,10))
        self.due_date_label.pack(pady=(0,5))
        self.due_date_entry.pack(fill='x', pady=(0,10))
        self.create_button.pack(side=tk.LEFT, expand=True, fill='x', padx=(0, 5))
        self.logout_button.pack(side=tk.LEFT, expand=True, fill='x', padx=(5, 0))

        self.load_projects()

    def load_projects(self):
        try:
            project_names = [project.name for project in self.projects]
            self.project_dropdown["values"] = project_names
            if project_names:
                self.project_dropdown.current(0)
        except Exception as e:
            messagebox.showerror("Project Loading Error", f"An unexpected error occurred while loading projects: {e}")

    def create_task(self):
        task_title = self.title_entry.get()
        task_description = self.description_entry.get("1.0", tk.END).strip()
        project_name = self.project_var.get()
        due_date = self.due_date_entry.get_date()

        if not task_title:
            messagebox.showerror("Error", "Task title cannot be empty.")
            return

        if not project_name:
            messagebox.showerror("Error", "Please select a project.")
            return

        project_id = None
        for project in self.projects:
            if project.name == project_name:
                project_id = project.id
                break

        if project_id:
            try:
                self.api.add_task(
                    content=task_title,
                    description=task_description,
                    project_id=project_id,
                    due_string=due_date.strftime('%Y-%m-%d') if due_date else None
                )
                self.title_entry.delete(0, tk.END)
                self.description_entry.delete("1.0", tk.END)
                messagebox.showinfo("Success", "Task created successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to create task: {e}")
        else:
            messagebox.showerror("Error", f"Could not find project ID for '{project_name}'.")

    def logout(self):
        if os.path.exists(TOKEN_FILE):
            os.remove(TOKEN_FILE)
        self.main_frame.pack_forget()
        self.token_entry.delete(0, tk.END)
        self.token_frame.pack(fill='x', expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoistApp(master=root)
    root.mainloop()