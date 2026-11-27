# Testing – Visitor Photo Slideshow

## 1. Testing Overview

Manual testing was performed to check the main features of the Visitor Photo Slideshow application.

## 2. Test Cases

| No. | Test Case | Expected Result | Status |
|---|---|---|---|
| 1 | Register a new visitor | Visitor should be registered successfully | Passed |
| 2 | Register using an existing email | Existing visitor should be identified | Passed |
| 3 | Upload valid JPG/PNG images | Images should upload successfully | Passed |
| 4 | Upload multiple photos | All selected valid photos should be saved | Passed |
| 5 | Upload an unsupported or invalid image | Invalid file should be rejected | Verify |
| 6 | Upload a file larger than 5 MB | File should be rejected | Verify |
| 7 | Upload without consent | Upload should not be allowed | Verify |
| 8 | Open slideshow | Available photos should appear | Passed |
| 9 | Click Previous and Next | Slideshow should navigate between photos | Passed |
| 10 | Upload a new photo while slideshow is running | New photo should appear after refresh | Passed |
| 11 | Initialize database again | Existing records should remain available | Passed |

## 3. Database Testing

The database was tested by:
- Registering visitors.
- Saving photo information.
- Checking the relationship between visitors and photos.
- Running database initialization again.
- Checking database reliability settings.

## 4. Slideshow Testing

The slideshow was tested to check:
- Automatic photo changes.
- Previous and Next controls.
- Full-screen functionality.
- Automatic refresh for newly uploaded photos.

## 5. Testing Conclusion

The main application features were tested manually. The registration, photo upload, database initialization and slideshow functionality worked as expected in the tests performed.

Some validation cases should be verified again before final submission.