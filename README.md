# Visitor Photo Slideshow

## 1. Introduction

Visitor Photo Slideshow is a web-based application developed using Python and Flask.

It allows visitors to register using their name and email address and upload their photos. Uploaded photos are automatically displayed on a slideshow screen.

Photos from returning visitors are also displayed if they are still active and have given consent.

## 2. Features

- Visitor registration using name and email.
- Identification of returning visitors using email.
- Multiple photo uploads.
- Image format and file size validation.
- Visitor consent before photo upload.
- Automatic photo slideshow.
- Previous and Next navigation.
- Full-screen slideshow mode.
- Automatic refresh to include newly uploaded photos.
- SQLite database for storing visitor and photo information.

## 3. Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Pillow
- python-dotenv

## 4. Project Structure

```text
Visitor-Photo-Slideshow/
│
├── app.py
├── database.py
├── init_db.py
├── requirements.txt
├── README.md
├── ASSUMPTIONS.md
├── ARCHITECTURE.md
├── AI_LOG.md
├── .env.example
├── .gitignore
│
├── instance/
│   └── database files
│
├── private_uploads/
│   └── uploaded images
│
├── static/
│   ├── css/
│   └── js/
│       └── slideshow.js
│
├── templates/
│   ├── index.html
│   ├── upload.html
│   └── slideshow.html
│
└── tests/
```

## 5. Requirements

- Python 3.x
- pip
- Web browser
- VS Code or another code editor

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Visitor-Photo-Slideshow
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the main project folder.

Add:

```env
SECRET_KEY=replace_with_your_own_secret_key
```

Generate a secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the generated value after `SECRET_KEY=` in your `.env` file.

### Step 6: Initialize the database

```bash
python init_db.py
```

### Step 7: Run the application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## 7. Application Pages

| Page | Purpose |
|---|---|
| Registration | Enter visitor name and email |
| Photo Upload | Upload photos and provide consent |
| Slideshow | Display uploaded photos automatically |

## 8. Upload Restrictions

- Supported formats: JPG, JPEG, PNG and WEBP.
- Maximum file size: 5 MB per photo.
- Maximum photos per upload: 10.
- Maximum image dimensions: 25 million pixels.

## 9. Database Design

The application uses two main SQLite tables:

**Visitors**
- visitor_id
- name
- email
- created_at

**Photos**
- photo_id
- visitor_id
- filename
- original_filename
- file_size
- consent_given
- is_active
- uploaded_at

One visitor can upload multiple photos.

## 10. Testing

Manual testing includes:

- New visitor registration.
- Returning visitor identification.
- Uploading valid photos.
- Rejecting invalid image files.
- Checking the file size limit.
- Checking photo consent.
- Displaying photos in the slideshow.
- Testing Previous and Next buttons.
- Checking automatic slideshow refresh.
- Checking database initialization.

See the project test plan and results for detailed testing information.

## 11. Limitations

- Email verification is not implemented.
- Visitor login and authentication are not implemented.
- Administrator authentication is not implemented.
- Photos are stored locally on the server.
- The application is designed for a small visitor-display environment.

## 12. Documentation

- [Assumptions](ASSUMPTIONS.md)
- [Architecture](ARCHITECTURE.md)
- [AI Usage Log](AI_LOG.md)

## 13. Author

Developed as part of MCA Assignment 1.

## 14. License

This project is developed for educational purposes.