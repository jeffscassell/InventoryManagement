import tkinter as tk

# Global variable to keep track of the currently open menu
current_menu = None

def create_signup_menu():
    global current_menu
    # Close the current menu if it exists
    if current_menu:
        current_menu.destroy()
    signup_window = tk.Toplevel()
    current_menu = signup_window
    signup_window.title("Sign Up")
    signup_window.geometry("640x480")
    signup_window.minsize(640, 480)  # Set minimum size
    signup_window.maxsize(640, 480)  # Set maximum size
    
    # Labels
    tk.Label(signup_window, text="Name:").place(relx=0.3, rely=0.3, anchor="center")
    tk.Label(signup_window, text="Last Name:").place(relx=0.3, rely=0.35, anchor="center")
    tk.Label(signup_window, text="Mobile Phone:").place(relx=0.3, rely=0.4, anchor="center")
    tk.Label(signup_window, text="Student ID (xyz123):").place(relx=0.3, rely=0.45, anchor="center")
    tk.Label(signup_window, text="University e-mail address:").place(relx=0.3, rely=0.5, anchor="center")
    tk.Label(signup_window, text="Password:").place(relx=0.3, rely=0.55, anchor="center")
    tk.Label(signup_window, text="Confirm Password:").place(relx=0.3, rely=0.6, anchor="center")
    
    # Entry fields
    name_entry = tk.Entry(signup_window)
    name_entry.place(relx=0.6, rely=0.3, anchor="center")
    last_name_entry = tk.Entry(signup_window)
    last_name_entry.place(relx=0.6, rely=0.35, anchor="center")
    phone_entry = tk.Entry(signup_window)
    phone_entry.place(relx=0.6, rely=0.4, anchor="center")
    id_entry = tk.Entry(signup_window)
    id_entry.place(relx=0.6, rely=0.45, anchor="center")
    email_entry = tk.Entry(signup_window)
    email_entry.place(relx=0.6, rely=0.5, anchor="center")
    password_entry = tk.Entry(signup_window, show="*")
    password_entry.place(relx=0.6, rely=0.55, anchor="center")
    confirm_password_entry = tk.Entry(signup_window, show="*")
    confirm_password_entry.place(relx=0.6, rely=0.6, anchor="center")
    
    # Message
    tk.Label(signup_window, text="Please fill all the fields below.", font=("Helvetica", 16)).place(relx=0.5, rely=0.2, anchor="center")
    tk.Label(signup_window, text="Your password must be at least 8 characters long.", font=("Helvetica", 10), fg="gray").place(relx=0.5, rely=0.65, anchor="center")
    
    def confirm_signup():
        # Get values from entry fields
        name = name_entry.get()
        last_name = last_name_entry.get()
        phone = phone_entry.get()
        student_id = id_entry.get()
        email = email_entry.get()
        password = password_entry.get()
        confirm_password = confirm_password_entry.get()
        
        # Check if any field is empty
        if not all([name, last_name, phone, student_id, email, password, confirm_password]):
            # Display error message
            error_window = tk.Toplevel(signup_window)
            error_window.title("Error")
            error_window.geometry("300x100")
            error_label = tk.Label(error_window, text="Please enter all the information!")
            error_label.pack(pady=20)
            return
        
        # Check if passwords match
        if password != confirm_password:
            # Display error message for mismatched passwords
            error_window = tk.Toplevel(signup_window)
            error_window.title("Error")
            error_window.geometry("300x100")
            error_label = tk.Label(error_window, text="Passwords you entered do not match!")
            error_label.pack(pady=20)
            return
        
        # Check if password is at least 8 characters long
        if len(password) < 8:
            # Display error message for short password
            error_window = tk.Toplevel(signup_window)
            error_window.title("Error")
            error_window.geometry("300x100")
            error_label = tk.Label(error_window, text="Please enter your password at least 8 characters long.")
            error_label.pack(pady=20)
            return
        
        # Display confirmation message
        confirmation_window = tk.Toplevel(signup_window)
        confirmation_window.title("Successful !")
        confirmation_window.geometry("300x200")
        confirmation_label = tk.Label(confirmation_window, text=f"Thank you for registering, {name} {last_name}!\n\n"
                                                              "All borrowed items should be returned in 2 weeks.")
        confirmation_label.pack(padx=20, pady=20)
    
    # Confirm button
    confirm_button = tk.Button(signup_window, text="Confirm", command=confirm_signup)
    confirm_button.place(relx=0.5, rely=0.7, anchor="center")

def login():
    login_window = tk.Toplevel()
    login_window.title("Login")
    login_window.geometry("640x480")
    login_window.minsize(640, 480)  # Set minimum size
    login_window.maxsize(640, 480)  # Set maximum size
    
    # Labels
    tk.Label(login_window, text="University Email address:").place(relx=0.3, rely=0.4, anchor="center")
    tk.Label(login_window, text="Password:").place(relx=0.3, rely=0.5, anchor="center")
    # Message
    tk.Label(login_window, text="Please enter your university e-mail and password.", font=("Helvetica", 16)).place(relx=0.5, rely=0.2, anchor="center")
    
    # Entry fields
    email_entry = tk.Entry(login_window)
    email_entry.place(relx=0.6, rely=0.4, anchor="center")
    password_entry = tk.Entry(login_window, show="*")
    password_entry.place(relx=0.6, rely=0.5, anchor="center")
    
    def validate_login():
        # Get values from entry fields
        email = email_entry.get()
        password = password_entry.get()
        
        # Not completed_Kenan. Placeholder validation - Replace with actual authentication logic
        if email == "example@example.com" and password == "password":
            login_window.destroy()
            # Replace this with the next step after successful login
            print("Login successful!")
        else:
            # Display error message for invalid credentials
            error_window = tk.Toplevel(login_window)
            error_window.title("Error")
            error_window.geometry("300x100")
            error_label = tk.Label(error_window, text="Invalid email or password!")
            error_label.pack(pady=20)
    
    # Login button
    login_button = tk.Button(login_window, text="Login", command=validate_login)
    login_button.place(relx=0.5, rely=0.6, anchor="center")

def initial_screen():
    initial_window = tk.Tk()
    initial_window.title("IoT Cybersecurity and Forensics Lab")
    initial_window.geometry("640x480")
    initial_window.resizable(False, False)
    
    # Welcome message
    welcome_label = tk.Label(initial_window, text="Welcome to the IoT Cybersecurity and Forensics Lab", font=("Helvetica", 16))
    welcome_label.place(relx=0.5, rely=0.3, anchor="center")
    
    # Login button
    login_button = tk.Button(initial_window, text="Login", command=login)
    login_button.place(relx=0.5, rely=0.6, anchor="center")
    
    # Sign up button
    signup_button = tk.Button(initial_window, text="Sign Up", command=create_signup_menu)
    signup_button.place(relx=0.5, rely=0.7, anchor="center")
    
    initial_window.mainloop()

if __name__ == "__main__":
    initial_screen()    
