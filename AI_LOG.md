# AI Usage Log – Visitor Photo Slideshow

AI tools were used during project development for guidance, debugging, code suggestions and documentation.

The following are examples of interactions during development.

## 1. Project Setup

**Prompt:** How can I create a Flask project with a proper folder structure?

**AI Assistance:** Suggested a project structure containing templates, static files, Python files and a virtual environment.

**Result:** Used the suggested structure to set up the project.

## 2. Database Creation

**Prompt:** How can I create an SQLite database for visitors and their uploaded photos?

**AI Assistance:** Suggested two tables: visitors and photos, connected using visitor_id.

**Result:** Created the database and tested visitor and photo records.

## 3. Visitor Registration

**Prompt:** How can I identify returning visitors using their email address?

**AI Assistance:** Suggested checking the email in the visitors table before inserting a new visitor.

**Result:** Implemented registration for new and returning visitors.

## 4. Photo Upload

**Prompt:** How can I upload multiple photos and validate their file types and sizes using Flask?

**AI Assistance:** Suggested using Flask file handling and Pillow for image validation.

**Result:** Implemented multiple photo uploads with file size and image format checks.

## 5. Slideshow Implementation

**Prompt:** How can I display uploaded photos automatically and refresh the slideshow when new photos are uploaded?

**AI Assistance:** Suggested creating a Flask API endpoint and using JavaScript to fetch and display photos periodically.

**Result:** Implemented automatic slideshow with Previous, Next and Full Screen controls.

## 6. Incorrect Suggestion – JavaScript File Not Loading

**Problem:** The slideshow JavaScript file was not loading and Flask showed a 404 error for `/static/js/slideshow.js`.

**AI Mistake:** The initial troubleshooting did not correctly identify the actual file-path problem.

**Correction:** Checked the file location using PowerShell and verified whether the file existed at the expected path. Corrected the file location so Flask could serve it.

**Result:** The JavaScript file loaded successfully and the slideshow started working.

## 7. Incorrect or Incomplete Suggestion – Photo Privacy

**Problem:** The application was updated to store photos outside the public static folder.

**AI Mistake:** The storage change was initially described as making photos private, but the photo-serving route did not require user authentication. Anyone who knows a valid photo URL may still access that photo.

**Correction:** Identified this limitation and clarified that storing files outside the static folder is not the same as implementing full access control. Documented the limitation honestly.

**Result:** Improved the accuracy of the project's privacy documentation.

## 8. Security and Database Improvements

**Prompt:** How can I improve the security of photo uploads and database reliability?

**AI Assistance:** Suggested secret-key configuration, image validation, upload limits, SQLite timeout settings, WAL mode and database indexes.

**Result:** Implemented the suggested improvements and performed manual testing.

## Conclusion

AI assistance helped with project planning, coding, debugging and documentation. However, AI suggestions were checked and tested before being used. Incorrect or incomplete suggestions were identified and corrected during development.