# 🛠️ Multi-Utility Toolkit

> **A versatile, all-in-one command-line toolkit built with Python** — designed to handle everyday tasks ranging from date calculations and math operations to file management and random data generation, all from a single, intuitive interface.

---

## 📌 Table of Contents

- [About the Project](#-about-the-project)
- [Flowchart](#-flowchart)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [License](#-license)

---

## 📖 About the Project

The **Multi-Utility Toolkit** is a Python-based command-line application that brings together seven commonly needed utilities under one roof. Instead of switching between multiple tools or scripts, users can simply run this program and perform a wide range of tasks — from calculating compound interest and generating secure passwords to creating and managing files — all without writing a single line of code.

Whether you're a **developer** looking for a quick utility belt during prototyping, or a **non-technical user** who simply needs to perform everyday digital tasks like formatting dates or generating OTPs, this toolkit is designed to be straightforward, fast, and reliable.

Think of it like a **Swiss Army knife for your terminal** — one tool, many capabilities.

---

## 🔀 Flowchart

The diagram below illustrates the complete program flow — from launch to exit — including every menu branch and sub-option.

![Multi-Utility Toolkit Flowchart](flowchart.png)

---

## ✨ Features

The toolkit is organized into **7 main modules**, each packed with sub-features:

| #  | Module | What It Does |
|----|--------|--------------|
| 1  | 📅 **Datetime & Time Operations** | Display current time, calculate date differences, format dates, run a stopwatch, or set a countdown timer |
| 2  | ➗ **Mathematical Operations** | Factorials, compound interest, trigonometry (sin/cos/tan), and area of geometric shapes |
| 3  | 🎲 **Random Data Generation** | Generate random numbers, lists, passwords, and OTPs |
| 4  | 🔑 **UUID Generator** | Instantly create universally unique identifiers |
| 5  | 📁 **File Operations** | Create, write, read, and append to files directly from the terminal |
| 6  | 🔍 **Module Explorer** | Inspect any Python module's attributes using `dir()` |
| 7  | 🚪 **Exit** | Gracefully exit the application |

---

## 📸 Screenshots

### 🏠 Main Menu & Countdown Timer (Choice 1 → Option 5)
![Countdown Timer](choice1_5.png)

---

### ➗ Mathematical Operations

**Factorial Calculation**
![Factorial](choice2_1.png)

**Compound Interest**
![Compound Interest](choice2_2.png)

**Trigonometric Calculations**
![Trigonometry](choice2_3.png)

**Area of Geometric Shapes — Circle**
![Area of Circle](choice2_4.png)

---

### 🎲 Random Data Generation

**Random Number**
![Random Number](choice3_1.png)

**Random List**
![Random List](choice3_2.png)

**Random Password**
![Random Password](choice3_3.png)

**Random OTP**
![Random OTP](choice3_4.png)

---

### 🔑 UUID Generation
![UUID](choice4.png)

---

### 📁 File Operations

**Create a New File**
![Create File](choice5_1.png)

**Write to a File**
![Write File](choice5_3.png)

**Read from a File**
![Read File](choice5_2.png)

**Append to a File**
![Append File](choice5_4.png)

---

### 🔍 Module Attribute Explorer
![Module Explorer](choice6.png)

---

### 🚪 Exit Screen
![Exit](choice7.png)

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10 or higher** is required (the `match-case` syntax was introduced in Python 3.10).
- No third-party libraries are needed — this toolkit uses **Python's standard library only**.

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/multi-utility-toolkit.git

# Navigate into the project directory
cd multi-utility-toolkit
```

### Running the Toolkit

```bash
python Multiutility.py
```

---

## 💻 Usage

Once the program starts, you'll be presented with a numbered menu. Simply type the number corresponding to the feature you want to use and press **Enter**.

```
===========================
Welcome to Multi-Utility Toolkit
===========================
Choose an option:
    1. Datetime and Time Operations
    2. Mathematical Operations
    3. Random Data Generation
    4. Generate Unique Identifiers (UUID)
    5. File Operations (Custom Module)
    6. Explore Module Attributes (dir())
    7. Exit
===========================
Enter your choice (1-7):
```

Each menu option leads to a sub-menu with more specific actions. Navigation is entirely keyboard-driven — no GUI required.

---

## 🗂️ Project Structure

```
multi-utility-toolkit/
│
├── Multiutility.py       # Main application script
├── README.md             # Project documentation
└── screenshots/          # Demo screenshots for documentation
```

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

<div align="center">

**Built with ❤️ using Python's Standard Library**

*If you found this project helpful, consider giving it a ⭐ on GitHub!*

</div>