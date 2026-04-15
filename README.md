# 🛡️ CyberGuard Security Suite

CyberGuard is a high-resolution, professional security utility designed to bridge the gap between user convenience and cryptographic safety. It provides a standalone workstation for real-time password strength analysis and secure credential generation.

## 🚀 Key Features

- **Real-Time Entropy Analysis:** Evaluates password complexity as you type using custom Regex patterns to detect lowercase, uppercase, digits, and symbols.
- **CSPRNG Generation:** Utilizes Python's `secrets` module (Cryptographically Secure Pseudo-Random Number Generator) for maximum unpredictability.
- **Dynamic Theme Engine:** Features a one-click toggle between **Light Mode** and **Dark Mode** to suit user preference and environment.
- **High-DPI Scaling:** Implemented Windows-native DPI awareness to ensure a sharp, blur-free interface on 4K and high-density displays.
- **One-Click Clipboard Integration:** Securely copy generated credentials with instant visual feedback.

## 🛠️ Technology Stack

- **Language:** Python 3.x
- **GUI Framework:** Tkinter (Custom themed)
- **Security Logic:** `secrets`, `re`, `string`
- **Distribution:** PyInstaller (Standalone Windows Executable)

## 📁 Project Structure

- `main.py`: The primary source code containing the UI logic and security engines.
- `app_icon.ico`: High-quality branding asset used for the application icon.
- `README.md`: Project documentation and technical overview.

## 📈 Future Scope

1. **Breach Detection:** Integrating the 'Have I Been Pwned' API to cross-reference passwords with known data leaks.
2. **Behavioral Ransomware Shield:** A directory-monitoring service to detect unauthorized encryption patterns.
3. **Multi-Platform Support:** Expanding the suite to macOS and Linux environments.

## 📄 License
This project was developed for educational purposes as part of a Cyber Security Capstone project.