# 📘 Alembic Setup & Usage Guide (FastAPI + SQLAlchemy)

## 🔹 1. Alembic Install करना
सबसे पहले अपने **virtual environment** activate करें और Alembic install करें:
```bash
pip install alembic
```

---

## 🔹 2. Alembic Initialize करना
अपने project root directory में run करें:
```bash
alembic init alembic
```

इससे:
- `alembic/` folder बनेगा  
- `alembic.ini` config file बनेगी  

---

## 🔹 3. Alembic Config Update करना
### 3.1 Database URL सेट करें
`alembic.ini` में यह line ढूँढें:
```ini
sqlalchemy.url = driver://user:pass@localhost/dbname
```
इसे update करें, जैसे SQLite के लिए:
```ini
sqlalchemy.url = sqlite:///./test.db
```
(Postgres/MySQL के लिए भी यहाँ change कर सकते हो)

---

### 3.2 Models Import करें
`alembic/env.py` में नीचे की तरफ add करें:

```python
from src.database import Base
from src.models import UserModel  # अपने models import करें

target_metadata = Base.metadata
```

👉 इससे Alembic आपके SQLAlchemy models से schema समझ पाएगा।

---

## 🔹 4. Migration बनाना
जब भी आप model में कुछ बदलते हो (new table, column add/remove), तो migration file बनाना होगा।

```bash
alembic revision --autogenerate -m "init users table"
```

इससे `alembic/versions/` में एक नया python file बनेगा, जिसमें create table statements होंगे।

---

## 🔹 5. Migration Apply करना (Upgrade DB)
Database को latest migration तक update करने के लिए:
```bash
alembic upgrade head
```

---

## 🔹 6. Rollback (Downgrade) करना
अगर last migration rollback करना हो:
```bash
alembic downgrade -1
```

---

## 🔹 7. Common Commands (Cheat Sheet)

| Command | Description |
|---------|-------------|
| `alembic init alembic` | Alembic initialize करता है |
| `alembic revision -m "msg"` | Empty migration file बनाता है |
| `alembic revision --autogenerate -m "msg"` | Models से migration auto generate करता है |
| `alembic upgrade head` | Database को latest migration पर ले जाता है |
| `alembic downgrade -1` | Last migration rollback करता है |
| `alembic current` | Current DB migration दिखाता है |
| `alembic history` | Migration history list करता है |

---

## 🔹 8. Example Flow (FastAPI + SQLite)
1. Project setup करो  
2. Models बनाओ (e.g. `UserModel`)  
3. Alembic init करो (`alembic init alembic`)  
4. Config update करो (`env.py` + `alembic.ini`)  
5. Migration बनाओ (`alembic revision --autogenerate -m "users table"`)  
6. Upgrade करो (`alembic upgrade head`)  
7. App run करो (`uvicorn main:app --reload`)  
