import cv2
import qrcode
import json
import tkinter as tk
from tkinter import messagebox
import webbrowser

# Try to import pyzbar; if missing, we'll fallback to OpenCV QRCodeDetector
try:
    from pyzbar.pyzbar import decode as pyzbar_decode
    PYZBAR_AVAILABLE = True
except Exception:
    PYZBAR_AVAILABLE = False

menu_data = {
    "restaurant": "Tasty Bites",
    "BBQ": [
        {"name": "Chicken BBQ", "price": 12.99},
        {"name": "Beef BBQ", "price": 15.99}
    ],
    "RICE SECTION": [
        {"name": "Fried Rice", "price": 8.99},
        {"name": "Biryani", "price": 10.99}
    ],
    "FAST FOOD": [
        {"name": "Burger", "price": 5.99},
        {"name": "Pizza", "price": 9.99}
    ],
    "SWEET": [
        {"name": "Ice Cream", "price": 3.99},
        {"name": "Cake", "price": 4.99}
    ]
}


class QRMenuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Menu App")
        self.root.geometry("500x700")
        self.root.configure(bg="#f4f4f9")
        self.menu = {}

        tk.Label(root, text="Restaurant QR Menu", font=("Arial", 16, "bold"), bg="#f4f4f9").pack(pady=10)

        tk.Button(root, text="Generate QR Code", command=self.generate_qr, font=("Arial", 12), bg="#4CAF50", fg="white").pack(pady=10)
        tk.Button(root, text="Scan QR Code", command=self.scan_qr_code, font=("Arial", 12), bg="#2196F3", fg="white").pack(pady=10)
        tk.Button(root, text="View Full Menu", command=self.view_menu, font=("Arial", 12), bg="#FF9800", fg="white").pack(pady=10)

        self.menu_display = tk.Text(root, wrap="word", height=20, width=50, bg="white", font=("Arial", 12))
        self.menu_display.pack(pady=10)

    def generate_qr(self):
        menu_json = json.dumps(menu_data)
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        qr.add_data(menu_json)
        qr.make(fit=True)
        img = qr.make_image(fill="black", back_color="white")
        img.save("restaurant_menu_qr.png")
        messagebox.showinfo("Success", "QR Code generated and saved as 'restaurant_menu_qr.png'.")

    def scan_qr_code(self):
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Could not access the camera. Make sure no other app is using it.")
            return

        detector = cv2.QRCodeDetector()  # OpenCV fallback
        while True:
            ret, frame = cap.read()
            if not ret:
                messagebox.showerror("Error", "Failed to capture image from camera.")
                break

            data = None
            # First try pyzbar if available (often more reliable)
            if PYZBAR_AVAILABLE:
                decoded_objects = pyzbar_decode(frame)
                if decoded_objects:
                    data = decoded_objects[0].data.decode("utf-8")
            else:
                # OpenCV fallback
                decoded_text, points, _ = detector.detectAndDecode(frame)
                if decoded_text:
                    data = decoded_text

            if data:
                try:
                    self.menu = json.loads(data)
                    self.display_menu()
                    self.generate_html()
                except json.JSONDecodeError:
                    messagebox.showerror("Error", "Decoded QR content is not valid JSON.")
                finally:
                    cap.release()
                    cv2.destroyAllWindows()
                    return

            cv2.imshow('QR Code Scanner - Press Q to Exit', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

    def display_menu(self):
        menu_text = ""
        if "restaurant" in self.menu:
            menu_text += f"Restaurant: {self.menu['restaurant']}\n" + "=" * 40 + "\n"
        for category, items in self.menu.items():
            if isinstance(items, list):
                menu_text += f"\n{category}:\n" + "-" * 30 + "\n"
                for item in items:
                    if isinstance(item, dict):
                        name = item.get("name", "Unknown Item")
                        price = item.get("price", 0)
                        menu_text += f"{name} - ${price:.2f}\n"
        self.menu_display.delete(1.0, tk.END)
        self.menu_display.insert(tk.END, menu_text)

    def generate_html(self):
        html_content = """<html>
<head><title>Restaurant Menu</title>
<style>
body { font-family: Arial, sans-serif; margin: 20px; background-color: #f4f4f9; color: #333; }
h1 { text-align: center; }
.category { background-color: #4CAF50; color: white; padding: 10px; margin-top: 20px; border-radius: 5px; }
ul { list-style-type: none; padding: 0; }
li { padding: 5px; }
.item-name { font-weight: bold; }
.item-price { color: #d9534f; }
</style>
</head><body><h1>Restaurant Menu</h1>"""
        if "restaurant" in self.menu:
            html_content += f"<h2>Welcome to {self.menu['restaurant']}!</h2>"
        for category in self.menu:
            if category != "restaurant":
                html_content += f"<div class='category'><h3>{category} Menu</h3><ul>"
                for item in self.menu[category]:
                    html_content += f"<li><span class='item-name'>{item['name']}</span> - <span class='item-price'>${item['price']:.2f}</span></li>"
                html_content += "</ul></div>"

        html_content += "</body></html>"
        with open("menu.html", "w", encoding="utf-8") as file:
            file.write(html_content)
        print("Menu has been saved to 'menu.html'.")

    def view_menu(self):
        webbrowser.open("menu.html")


if __name__ == "__main__":
    root = tk.Tk()
    app = QRMenuApp(root)
    root.mainloop()
