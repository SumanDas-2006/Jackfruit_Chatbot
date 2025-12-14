import wx
from datetime import datetime
import os
import shutil

# ----------------------------
# CHATBOT LOGIC
# ----------------------------
responses = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello! How can I help you?",
    "how are you": "I'm doing great!",
    "what is your name": "I'm chatbot 2.O.",
    "how can you help me": "I can assist you in your work!"
}

def greeting():
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        return "Good Morning!"
    elif 12 <= current_hour < 17:
        return "Good Afternoon!"
    elif 17 <= current_hour < 21:
        return "Good Evening!"
    else:
        return "Good Night!"

# ----------------------------
# TO-DO LIST FUNCTION
# ----------------------------
def todo_part():
    tasks = []

    print("🤖 Hello! I am your Personal To-Do List Assistant!")
    print("You can type: add / view / remove / clear / exit")

    while True:
        command = input("\nWhat would you like to do? ").lower()

        if command == "add":
            print("Enter tasks separated by commas:")
            items = input("Tasks: ")
            for task in items.split(","):
                if task.strip():
                    tasks.append(task.strip())
            print("✔ Tasks added successfully!")

        elif command == "view":
            if not tasks:
                print("📭 Your to-do list is empty.")
            else:
                print("📌 Your Tasks:")
                for i, t in enumerate(tasks, 1):
                    print(f"{i}: {t}")

        elif command == "remove":
            if not tasks:
                print("❌ No tasks to remove.")
            else:
                print("📌 Current Tasks:")
                for i, t in enumerate(tasks, 1):
                    print(f"{i}: {t}")

                nums = input("Enter task numbers to remove: ").split(",")
                nums = sorted([int(n) for n in nums if n.strip().isdigit()], reverse=True)

                for n in nums:
                    if 1 <= n <= len(tasks):
                        tasks.pop(n - 1)
                print("🗑 Selected tasks removed!")

        elif command == "clear":
            tasks = []
            print("🧹 All tasks cleared!")

        elif command == "exit":
            print("👋 Goodbye!")
            break

        else:
            print("❓ Unknown command")

# ----------------------------
# FILE ORGANIZER FUNCTION
# ----------------------------
def file_organizer_part():

    SMALL = 1 * 1024 * 1024
    MEDIUM = 10 * 1024 * 1024

    def get_size_category(size):
        if size < SMALL:
            return "Small"
        elif size < MEDIUM:
            return "Medium"
        else:
            return "Large"

    path = input("\nEnter the folder path you want to organize: ").strip()

    if not os.path.isdir(path):
        print("\n❌ Invalid folder path.")
        return

    print(f"\nOrganizing files in: {path}\n")

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        if os.path.isdir(file_path):
            continue

        ext = filename.split(".")[-1].lower() if "." in filename else "no_extension"

        type_folder = os.path.join(path, ext)

        size = os.path.getsize(file_path)
        size_cat = get_size_category(size)

        size_folder = os.path.join(type_folder, size_cat)
        os.makedirs(size_folder, exist_ok=True)

        shutil.move(file_path, os.path.join(size_folder, filename))

        print(f"Moved: {filename} → {ext}/{size_cat}")

    print("\n✔ All files organized successfully!")

# ----------------------------
# CUSTOM PANEL WITH GRADIENT
# ----------------------------
class GradientPanel(wx.Panel):
    def __init__(self, parent):
        super().__init__(parent)
        self.Bind(wx.EVT_PAINT, self.on_paint)

    def on_paint(self, event):
        dc = wx.PaintDC(self)
        w, h = self.GetSize()
        # Vertical blue gradient
        dc.GradientFillLinear((0, 0, w, h),
                              wx.Colour(10, 30, 80),
                              wx.Colour(30, 60, 150),
                              wx.SOUTH)

# ----------------------------
# GUI CLASS
# ----------------------------
class ChatbotGUI(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Chatbot 2.O", size=(600, 550))

        panel = GradientPanel(self)
        vbox = wx.BoxSizer(wx.VERTICAL)

        # Chat display box
        self.chat_area = wx.TextCtrl(panel, style=wx.TE_MULTILINE | wx.TE_READONLY)
        self.chat_area.SetMinSize((550, 350))
        vbox.Add(self.chat_area, 1, wx.ALL | wx.EXPAND, 10)

        # Input + Send
        hbox_input = wx.BoxSizer(wx.HORIZONTAL)
        self.input_box = wx.TextCtrl(panel)
        self.input_box.SetMinSize((400, 40))
        send_btn = wx.Button(panel, label="Send")
        send_btn.Bind(wx.EVT_BUTTON, self.on_send)
        hbox_input.Add(self.input_box, 3, wx.ALL | wx.EXPAND, 5)
        hbox_input.Add(send_btn, 1, wx.ALL | wx.EXPAND, 5)
        vbox.Add(hbox_input, 0, wx.EXPAND)

        # To-Do + File Organizer Buttons
        hbox_buttons = wx.BoxSizer(wx.HORIZONTAL)
        btn_todo = wx.Button(panel, label="Run To-Do List")
        btn_file = wx.Button(panel, label="Run File Organizer")

        # ORIGINAL COLORS
        btn_todo.SetBackgroundColour("red")
        
        btn_file.SetBackgroundColour("red")
        

        # ---------- NEON GLOW EFFECT ----------
        self.add_neon_effect(btn_todo, glow_color=wx.Colour(0, 180, 255))
        self.add_neon_effect(btn_file, glow_color=wx.Colour(0, 180, 255))
        # --------------------------------------

        btn_todo.Bind(wx.EVT_BUTTON, lambda e: todo_part())
        btn_file.Bind(wx.EVT_BUTTON, lambda e: file_organizer_part())

        hbox_buttons.Add(btn_todo, 1, wx.ALL | wx.EXPAND, 10)
        hbox_buttons.Add(btn_file, 1, wx.ALL | wx.EXPAND, 10)

        vbox.Add(hbox_buttons, 0, wx.EXPAND)

        panel.SetSizer(vbox)
        self.Show()

        self.print_bot("Hello! I am Chatbot 2.O. Say hi to start!")

    # -------------------------------------
    # NEON BUTTON EFFECT
    # -------------------------------------
    def add_neon_effect(self, button, glow_color):
        original_color = button.GetBackgroundColour()

        def on_hover(event):
            button.SetBackgroundColour(glow_color)
            button.SetForegroundColour("black")
            button.Refresh()
            event.Skip()

        def on_leave(event):
            button.SetBackgroundColour(original_color)
            button.SetForegroundColour("white")
            button.Refresh()
            event.Skip()

        button.Bind(wx.EVT_ENTER_WINDOW, on_hover)
        button.Bind(wx.EVT_LEAVE_WINDOW, on_leave)

    # ----------------------------
    # CHAT METHODS
    # ----------------------------
    def print_user(self, msg):
        self.chat_area.AppendText(f"You: {msg}\n")

    def print_bot(self, msg):
        self.chat_area.AppendText(f"Bot: {msg}\n\n")

    def on_send(self, event):
        user_msg = self.input_box.GetValue().strip()
        if not user_msg:
            return
        self.print_user(user_msg)
        self.input_box.Clear()
        self.handle_message(user_msg.lower())

    def handle_message(self, msg):
        if "hi" in msg or "hello" in msg:
            self.print_bot(greeting())
        elif msg in responses:
            self.print_bot(responses[msg])
        elif msg == "bye":
            self.print_bot("Bye! Have a great day! 👋")
        else:
            self.print_bot("I don't understand that. Try greetings like 'hi' or 'hello'.")

# ----------------------------
# RUN APP
# ----------------------------
if __name__ == "__main__":
    app = wx.App()
    frame = ChatbotGUI()
    app.MainLoop()
