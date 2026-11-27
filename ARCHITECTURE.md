# System Architecture – Visitor Photo Slideshow

## 1. Project Overview

The Visitor Photo Slideshow is a web-based application that allows visitors to register using their name and email address and upload their photos.

After uploading, the photos are automatically displayed on a slideshow screen. Photos uploaded by previous visitors are also included if they are still active and have consent.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend web framework |
| SQLite | Stores visitor and photo information |
| HTML | Creates web pages |
| CSS | Designs and styles the application |
| JavaScript | Controls slideshow functionality |
| Pillow | Validates uploaded image files |
| python-dotenv | Loads secret configuration from the .env file |

## 3. System Components

### Frontend
- Visitor registration page
- Photo upload page
- Slideshow display page
- Previous, Next and Full Screen controls

### Backend
- Handles visitor registration.
- Identifies returning visitors using email addresses.
- Validates and saves uploaded photos.
- Provides photo information through an API.
- Serves uploaded photos using their database records.

### Database
SQLite stores two main types of information:

**Visitors Table**
- visitor_id
- name
- email
- created_at

**Photos Table**
- photo_id
- visitor_id
- filename
- original_filename
- file_size
- consent_given
- is_active
- uploaded_at

The photos table is connected to the visitors table using visitor_id.

### File Storage
- Uploaded image files are stored in the `private_uploads/` directory.
- Photo information is stored in the SQLite database.

## 4. Application Workflow

1. Visitor opens the application.
2. Visitor enters their name and email address.
3. The application checks whether the email already exists.
4. A new visitor is registered, or an existing visitor is identified.
5. Visitor uploads photos and gives display consent.
6. Flask validates the uploaded image files.
7. Valid photos are saved on the server.
8. Photo information is stored in the SQLite database.
9. The slideshow gets photo information from the `/api/photos` endpoint.
10. JavaScript displays the photos automatically.
11. The slideshow periodically refreshes its photo list to include newly uploaded photos.

## 5. Architecture Diagram

```mermaid
flowchart TD
    A[Visitor] --> B[Web Application]
    B --> C[Registration]
    C --> D[Flask Backend]
    D --> E[(SQLite Database)]
    B --> F[Photo Upload]
    F --> G[Image Validation using Pillow]
    G --> H[Store Images]
    H --> I[private_uploads Folder]
    G --> E
    J[Slideshow Screen] --> K[JavaScript]
    K --> L[Flask API: /api/photos]
    L --> E
    K --> M[Photo Display]
    M --> N[Flask Photo Route]
    N --> I
```

## 6. Database Relationship

- One visitor can upload multiple photos.
- Each photo belongs to one visitor.
- The `visitor_id` field connects the photos table with the visitors table.
- SQLite foreign key support maintains this relationship.

## 7. Slideshow Working

- JavaScript fetches the photo list from `/api/photos`.
- The first available photo is displayed.
- Each photo is displayed for approximately 5 seconds.
- Previous and Next buttons allow manual navigation.
- The photo list refreshes approximately every 10 seconds.
- Newly uploaded photos can appear without restarting the slideshow.

## 8. Security and Privacy

- The secret key is loaded from the `.env` file.
- The `.env` file is excluded from Git.
- Image extensions and actual image formats are checked.
- File size and image dimensions are limited.
- Uploaded images are stored outside the public static directory.
- Visitor consent is required before uploading.

**Current limitations:** Visitor login, email verification and administrator authentication are not implemented. The photo-serving route does not require individual user authentication.

## 9. Conclusion

The application uses a simple three-part architecture: frontend, Flask backend and SQLite database. It provides visitor registration, photo uploading, image validation and automatic slideshow display.