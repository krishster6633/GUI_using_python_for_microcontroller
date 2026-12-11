# Arduino Serial GUI Controller
This helps to interact with the microcontroller without any expertise in C++ Programming language,via a very friendly simple GUI made using python.
A Python-based Graphical User Interface (GUI) designed to communicate with and control Arduino microcontrollers over a Serial interface. This application allows users to send commands, send/receive data, and monitor hardware states in real time.

---

## Features

* **Serial Connection Management**: Easily select available COM ports and configure baud rates for seamless hardware connection.
* **Real-time Serial Communication**: Transmit commands to the microcontroller and display incoming serial responses in real time.
* **Interactive Control Interface**: Graphical controls (buttons, inputs, and toggles) to trigger specific microcontroller tasks.
* **Standalone Deployment**: Pre-configured build setups for packaging into standalone desktop executables (`.exe`).

---

## Dependencies

* **Python**: `3.8` or higher
* **PyQt5** / **Tkinter**: For building the graphical user interface.
* **pyserial**: For managing serial communication between Python and Arduino hardware.
* **PyInstaller** *(Optional)*: For bundling the Python script into a executable application.

To install the required Python libraries, run:

```bash
pip install pyserial PyQt5
