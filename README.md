# MascotaLink 🐾

A full-stack web application designed for veterinary clinics and pet management services. Built with **Python (Flask)**, **SQLite**, and **Jinja2 templates**, MascotaLink streamlines patient records (pets), client registration (owners), and appointment scheduling through an intuitive CRUD interface.

---

## 🚀 Key Modules & Features

- **🐾 Pet Records Management (`nueva_mascota.html`, `ver_mascotas.html`):** Register and track pets with detailed clinical and profile data (species, name, attributes).
- **👤 Client / User Profiles (`nuevo_usuario.html`, `ver_usuarios.html`):** Manage pet owners, contact information, and account associations.
- **📅 Appointment Scheduling (`nueva_cita.html`):** Book and organize veterinary appointments, linking registered pets with their respective owners and dates.
- **🗄️ Relational Data Persistence:** Powered by SQLite (`mascotaslink.db`), handling relational mappings between owners, pets, and medical appointments.
- **🖥️ Dynamic Server-Side Rendering:** Clean separation of presentation and business logic using Flask routing and Jinja2 templating.

---

## 🛠 Tech Stack

- **Backend:** Python 3.x, Flask
- **Database:** SQLite (`mascotaslink.db`) / SQLAlchemy
- **Frontend:** HTML5, CSS3, JavaScript, Jinja2 Templating
- **Static Assets:** Custom media handling (`cat.jpg`, `dog.jpg`, `rabbit.jpg`)

---

## 📁 Repository Structure

```text
mascotaslink/
├── instance/
│   └── mascotaslink.db      # Pre-configured SQLite relational database
├── static/                  # Media files and front-end static assets
│   ├── cat.jpg
│   ├── dog.jpg
│   └── rabbit.jpg
├── templates/               # Server-rendered HTML templates (Jinja2)
│   ├── index.html           # Main dashboard / home view
│   ├── nueva_cita.html      # Appointment booking form
│   ├── nueva_mascota.html   # Pet registration form
│   ├── nuevo_usuario.html   # Owner / client registration form
│   ├── ver_mascotas.html    # Pets directory and records list
│   └── ver_usuarios.html    # Users / owners directory
├── app.py                   # Main Flask application, routing, and database models
└── requirements.txt         # Project dependencies
⚙️ Getting Started (Local Development)
1. Clone the repository
Bash
git clone [https://github.com/santisazalema/mascotaslink.git](https://github.com/santisazalema/mascotaslink.git)
cd mascotaslink
2. Create and activate a virtual environment
Bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
3. Install dependencies
Bash
pip install -r requirements.txt
4. Run the server
Bash
python app.py
Open http://127.0.0.1:5000/ in your browser to view the application.

📌 Architecture Highlights
Full CRUD Workflow: Implements end-to-end data creation, retrieval, and relational association across users, pets, and appointments.

Lightweight Footprint: Standalone database configuration with zero external dependencies required for initial local deployment.

Extensible Schema: Ready to integrate with production databases (PostgreSQL/MySQL) and RESTful API endpoints.

📄 License
This project is open-source and available under the MIT License.


---

### Cómo pegarlo:
1. En GitHub, haz clic en el botón **`Add a README`** (o en el botón `+` arriba a la derecha de los archivos > *Create new file*).
2. Nómbralo **`README.md`**.
3. Pega este contenido tal cual y dale a **`Commit changes`**. Con esto tu repositorio qu
