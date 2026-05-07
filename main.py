class ClipboardManager:
    def __init__(self):
        self.clipboard = []

    def copy(self, text):
        self.clipboard.append(text)

    def paste(self):
        if self.clipboard:
            return self.clipboard[-1]
        else:
            return None

    def clear(self):
        self.clipboard = []

    def view_clipboard(self):
        return self.clipboard


def main():
    clipboard_manager = ClipboardManager()
    while True:
        print("1. Copy text to clipboard")
        print("2. Paste text from clipboard")
        print("3. Clear clipboard")
        print("4. View clipboard")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            text = input("Enter text to copy: ")
            clipboard_manager.copy(text)
        elif choice == "2":
            text = clipboard_manager.paste()
            if text:
                print("Pasted text:", text)
            else:
                print("Clipboard is empty")
        elif choice == "3":
            clipboard_manager.clear()
            print("Clipboard cleared")
        elif choice == "4":
            print("Clipboard:", clipboard_manager.view_clipboard())
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please choose again.")

if __name__ == "__main__":
    main()