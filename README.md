# 🔐 Random Password Generator

> A modern and secure Random Password Generator built using Python, Flask, HTML, CSS, and JavaScript with advanced password customization, strength analysis, clipboard support, and password history tracking.

---

# ✨ Features

✅ Generate Strong & Secure Passwords  
✅ Adjustable Password Length  
✅ Include Uppercase Letters  
✅ Include Lowercase Letters  
✅ Include Numbers  
✅ Include Symbols  
✅ Exclude Specific Characters  
✅ Password Strength Checker  
✅ Copy Password to Clipboard  
✅ Password History Tracking  
✅ Responsive Modern UI  
✅ Flask REST API Backend  
✅ JSON-based Storage System  
✅ Beginner-Friendly Project Structure  

---

# 🛠️ Tech Stack

- Python
- Flask
- Flask-CORS
- HTML5
- CSS3
- JavaScript
- JSON

---

# 📂 Project Structure

```bash
random_password_generator/
│
├── app.py
├── config.py
├── password_routes.py
├── password_controller.py
├── password_service.py
├── strength_checker.py
├── passwords.json
├── requirements.txt
│
├── index.html
├── style.css
└── script.js
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git remote add origin https://github.com/zeba570/OIBSIP_python_5.git 
```

---

## 2️⃣ Navigate Into Project

```bash
cd random_password_generator
```

---

## 3️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Run Flask Server

```bash
python app.py
```

---

## 5️⃣ Open Frontend

Open:

```bash
index.html
```

OR use VS Code Live Server.

---

# 🔥 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/generate` | Generate Password |
| GET | `/history` | Fetch Password History |

---

# 🧠 How It Works

1. User selects password preferences.
2. Frontend sends request to Flask backend.
3. Backend generates secure random password.
4. Password strength is analyzed.
5. Generated password is saved in JSON history.
6. Frontend displays password instantly.

---

# 🔐 Password Strength Levels

| Strength | Criteria |
|---|---|
| Weak | Small length or fewer character types |
| Medium | Combination of letters & numbers |
| Strong | Uppercase + Lowercase + Numbers + Symbols |

---

# 🚀 Future Improvements

- User Authentication
- Database Integration (MongoDB/MySQL)
- Dark/Light Theme Toggle
- Password Expiry Reminder
- AES Encryption
- Export Passwords Feature
- Voice-Based Password Generation
- AI Password Suggestions

---

# 💻 Commands Used

## Install Dependencies

```bash
pip install flask flask-cors
```

## Run Application

```bash
python app.py
```


# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Developer

**Zeba**

🔹 Python Developer  
🔹 Web Development Enthusiast  
🔹 Open Source Learner  
🔹 Passionate About Cyber Security Projects  

---


# 🔗 GitHub Repository

```bash
https://github.com/zeba570/OIBSIP_python_5.git 
```

---

# 🚀 Final Output

A fully functional and modern Random Password Generator Web Application capable of generating highly secure passwords with advanced customization and professional architecture.
