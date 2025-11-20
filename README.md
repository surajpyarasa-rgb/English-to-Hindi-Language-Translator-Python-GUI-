# English-to-Hindi-Language-Translator-Python-GUI-
A simple Python GUI application that translates English text to Hindi using Google Translate API, built with Tkinter and multithreading for smooth performance.


# 🌐 English to Hindi Language Translator (Python GUI)

A simple and user-friendly **English to Hindi language translator** built using Python.  
The application uses **Tkinter** for GUI and **googletrans** for translation along with **multithreading** to prevent UI freezing.

---

## ✨ Features
- 📝 Translate English text to Hindi  
- 🧵 Smooth performance using multithreading  
- 🎨 Clean and simple Tkinter GUI  
- 🔄 Clear button to reset input/output fields  
- 📜 Scrollable text areas for long text  

---

## 🛠️ Technologies Used
- **Python 3**
- **Tkinter** – GUI library  
- **googletrans** – Translation library  
- **Threading** – For non-blocking translation  

---

## 📁 Project Structure
```
language_convertergui.py
```

---

## ▶️ How to Run

### 1️⃣ Install required package
```
pip install googletrans==4.0.0-rc1
```
> Note: Other versions may cause errors.

### 2️⃣ Run the script
```
python language_convertergui.py
```

---

## 📌 How It Works
- User enters English text in the left text box  
- When "Translate to Hindi" is pressed:  
  - A background thread performs translation  
  - GUI stays responsive  
- Result appears in the right text box  

---

## 🖼️ GUI Preview
(Text-based description for now—add screenshot later)
- Title: **English to Hindi Translator**
- Two text boxes:
  - Left: English input  
  - Right: Hindi output  
- Buttons:
  - **Translate to Hindi**  
  - **Clear**  

---

## 🔧 Code Highlights

### ✔ Multithreading for smooth UI  
The translation runs in a background thread:
```python
threading.Thread(target=thread_func, daemon=True).start()
```

### ✔ Google Translate Integration  
```python
translated = translator.translate(input_text, src='en', dest='hi')
```

---

## 👨‍💻 Author
Your Name (GitHub Username)  
Feel free to customize this section.

---

## 📜 License  
This project is open-source.  
You may add a license (MIT recommended).

---


