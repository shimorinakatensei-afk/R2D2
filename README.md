# R2D2
A Python-based Proof of Concept (PoC) demonstrating **GUI-based Denial of Service (DoS)** techniques closer to "Kiosk Mode" implementation.
# 🤖 R2D2 Screen Takeover PoC

A Python-based Proof of Concept (PoC) demonstrating **GUI-based Denial of Service (DoS)** techniques closer to "Kiosk Mode" implementation. 

This script creates a full-screen, topmost window that simulates a system compromise screen, blocking user interaction with the underlying OS interface.

## ⚠️ Disclaimer
**For educational purposes only.** This software is designed to demonstrate how graphical user interfaces can be used to restrict user flow (e.g., in ATMs or public terminals). Do not use this code for malicious purposes.

## 🛠️ Technical Implementation

The script utilizes the `tkinter` standard library to interact with the window manager:
* **Override Redirect**: Removes standard window decorations (title bar, close buttons).
* **Topmost Attribute**: Forces the window to stay above all other applications (simulating a screen locker).
* **Event Binding**: Captures keyboard and mouse inputs to control the flow.

## 🚀 Usage

1.  **Clone the repository**
    ```bash
    git clone git clone https://github.com/shimorinakatensei-afk/R2D2.git https://github.com/shimorinakatensei-afk/R2D2
    ```

2.  **Run the payload**
    ```bash
    python main.py
    ```

3.  **Exit Mechanism**
    * Press `ESC` or Click anywhere to terminate the script (Kill Switch).
## 💻 Stack
* Python 3.x
* Tkinter (GUI)
