# PyQt5 Digital Clock ⏰

A simple desktop digital clock application built using **Python** and **PyQt5**.  
Displays the current time in hours, minutes, and seconds with a customizable digital font and responsive UI.

---

## ✨ Features

- Real-time clock updates every second using `QTimer`  
- Displays current system time in `hh:mm:ss AM/PM` format  
- Custom digital font (DS-DIGI.TTF) for authentic digital display  
- Clean, minimalistic user interface with centered time  

---

## 🛠️ Technologies Used

- Python 3
- PyQt5

---

## 🚀 How It Works

- `QTime` gets the current system time  
- `QTimer` triggers updates every 1000 milliseconds (1 second)  
- `QLabel` displays the time, updated by the `updatetime` function  

---

## ▶️ How to Run

1. Install PyQt5:
   ```bash
   pip install PyQt5
