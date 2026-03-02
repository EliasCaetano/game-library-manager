# 🎮 Game Library Manager

A simple game library management system built with **Python** and **PostgreSQL**.
This project demonstrates a complete **CRUD workflow**, database modeling, and Python–SQL integration.

---

## 🚀 Features

* ✅ Add new games
* ✅ List all games
* ✅ Update game status
* ✅ Delete games
* ✅ View best-rated game
* ✅ PostgreSQL integration
* ✅ Organized project structure

---

## 🛠️ Tech Stack

* **Python 3.14.3**
* **PostgreSQL**
* **psycopg2**
* **SQL**
* **VS Code**

---

## 📁 Project Structure

```
game-library-manager/
│
├── src/
│   ├── database.py
│   ├── game_repository.py
│   └── main.py
│
├── sql/
│   └── schema.sql
│
├── requirements.txt
└── README.md
```

---

## 🗄️ Database Schema

```sql
CREATE TABLE IF NOT EXISTS games (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    genre VARCHAR(50),
    platform VARCHAR(50),
    release_year INT,
    rating DECIMAL(3,1),
    status VARCHAR(20)
);
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/EliasCaetano/game_library_manager.git
cd game-library-manager
```

---

### 2️⃣ Create the PostgreSQL database

```sql
CREATE DATABASE game_library;
```

---

### 3️⃣ Run the schema

Execute the SQL file located in:

```
sql/schema.sql
```

---

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 5️⃣ Configure database connection

Edit **src/database.py**:

```python
return psycopg2.connect(
    host="localhost",
    database="game_library",
    user="postgres",
    password="YOUR_PASSWORD"
)
```

---

### 6️⃣ Run the application

```bash
python src/main.py
```

---

## 🎯 Example Usage

```
🎮 GAME LIBRARY MANAGER
1. Add game
2. List games
3. Update status
4. Delete game
5. Best rated game
0. Exit
```

---

## 🧠 Concepts Demonstrated

* CRUD operations
* Relational database design
* SQL queries
* Python database integration
* Layered project structure
* Basic error handling

---

## 👨‍💻 Author

**Elias Caetano**

If you liked this project, feel free to connect with me on LinkedIn!

---

## 📜 License

This project is for educational and portfolio purposes.
