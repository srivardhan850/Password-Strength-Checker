# Password Strength Checker

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.2.2-blueviolet.svg)](https://customtkinter.tomschimansky.com/)

Enterprise-grade **GUI Password Analyzer** with real-time entropy calculation, brute-force crack time estimates, and policy compliance checks.

## ✨ **Features**
- 🔍 **Real-time Analysis** - Updates as you type
- ⏱️ **Crack Time Estimation** - 100B guesses/second (modern GPU attack)
- 🎨 **Dark Theme GUI** - Professional CustomTkinter interface
- ✅ **Policy Compliance** - Length, character mix suggestions
- 📊 **Visual Progress Bar** - Color-coded strength meter

## 🚀 **Quick Start**
```bash
pip install customtkinter
cd Password-Strength-Checker
python source.py
```

## 📈 **How It Works**
```
Entropy = length × log₂(character_pool_size)
Crack Time = (pool^length) / 100,000,000,000 guesses/second
```

**Example Results:**
| Password | Strength | Crack Time |
|----------|----------|------------|
| `password` | 🔴 WEAK | Instantly |
| `P@ssw0rd12!` | 🟢 STRONG | Millions of years |

## 🛠️ **Requirements**
- Python 3.8+
- `customtkinter` (`pip install customtkinter`)

## 📁 **Files**
- `source.py` - Main application

---
**Built with ❤️ for enterprise security awareness**

