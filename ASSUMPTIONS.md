# Assumptions

The following assumptions were made while developing the Visitor Photo Slideshow application.

1. **Visitor Identification**
   - Each visitor is identified using their email address.
   - If a visitor registers again using the same email address, the existing visitor record is used.
   - Email verification and password-based login are not included.

2. **Photo Upload**
   - Visitors can upload JPG, JPEG, PNG and WEBP images.
   - Each photo can be a maximum of 5 MB.
   - A visitor can upload a maximum of 10 photos in one upload.
   - Only valid image files are accepted.

3. **Photo Consent and Privacy**
   - Visitors must provide consent before uploading photos.
   - Visitors understand that their photos may appear on a shared slideshow screen.
   - Uploaded photos remain stored until removed by the application administrator.
   - The slideshow displays only active photos for which consent has been given.

4. **Slideshow**
   - Photos are displayed automatically.
   - Each photo is displayed for approximately 5 seconds.
   - The slideshow refreshes its photo list periodically to detect newly uploaded photos.
   - Previous and Next controls are available.

5. **Database and Storage**
   - SQLite is used to store visitor and photo information.
   - Uploaded image files are stored locally on the server.
   - The application is designed for a small visitor-display environment.

6. **Internet and Deployment**
   - The application is assumed to run on a computer or server connected to the same network as the display.
   - A browser on a computer or smart TV is used to display the slideshow.

7. **Limitations**
   - Email verification and visitor authentication are not implemented.
   - Administrator authentication is not currently implemented.
   - Photo access is not protected by individual visitor accounts or login.