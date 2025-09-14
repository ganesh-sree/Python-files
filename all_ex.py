import tkinter as tk

window = tk.Tk()
window.title("Login GUI")

# Username label and entry
tk.Label(window, text="Username:").pack()
username_entry = tk.Entry(window)
username_entry.pack()

# Password label and entry
tk.Label(window, text="Password:").pack()
password_entry = tk.Entry(window, show="*")
password_entry.pack()

# Login button
def login():
    username = username_entry.get()
    password = password_entry.get()
    print("Username:", username)
    print("Password:", password)

tk.Button(window, text="Login", command=login).pack()

window.mainloop()



