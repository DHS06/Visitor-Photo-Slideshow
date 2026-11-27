
console.log("Slideshow JavaScript is loaded!");

let photos = [];
let currentIndex = 0;

const slideImage = document.getElementById("slide-image");
const emptyMessage = document.getElementById("empty-message");
const photoCounter = document.getElementById("photo-counter");

// Check whether HTML elements exist
if (!slideImage || !emptyMessage || !photoCounter) {
    console.error("Slideshow HTML elements are missing!");
}


// Display current photo
function showPhoto() {

    if (photos.length === 0) {

        slideImage.style.display = "none";
        emptyMessage.style.display = "block";
        emptyMessage.textContent = "Waiting for photos...";
        photoCounter.textContent = "0 / 0";

        return;
    }

    currentIndex = currentIndex % photos.length;

    const photo = photos[currentIndex];

    // Set the image source
    slideImage.onload = function () {

        slideImage.style.display = "block";
        emptyMessage.style.display = "none";

    };

    // Handle image loading error
    slideImage.onerror = function () {

        console.error("Unable to display image:", photo.url);

        slideImage.style.display = "none";
        emptyMessage.style.display = "block";
        emptyMessage.textContent = "Unable to load this photo.";

    };

    slideImage.src = photo.url;

    photoCounter.textContent =
        `${currentIndex + 1} / ${photos.length}`;

    console.log("Displaying photo:", photo.url);
}


// Move to next photo
function nextPhoto() {

    if (photos.length === 0) {
        return;
    }

    currentIndex = (currentIndex + 1) % photos.length;

    showPhoto();
}


// Move to previous photo
function previousPhoto() {

    if (photos.length === 0) {
        return;
    }

    currentIndex =
        (currentIndex - 1 + photos.length) % photos.length;

    showPhoto();
}


// Load photos from Flask backend
async function loadPhotos() {

    try {

        console.log("Loading photos from Flask...");

        const response = await fetch("/api/photos", {
            cache: "no-store"
        });

        if (!response.ok) {
            throw new Error(
                "Server error: " + response.status
            );
        }

        const latestPhotos = await response.json();

        console.log("Photos received:", latestPhotos);

        // Remember the currently displayed photo
        const currentPhotoId =
            photos.length > 0
                ? photos[currentIndex].photo_id
                : null;

        // Update photo list
        photos = latestPhotos;

        if (photos.length === 0) {

            currentIndex = 0;

        } else if (currentPhotoId !== null) {

            const newIndex = photos.findIndex(
                photo => photo.photo_id === currentPhotoId
            );

            currentIndex = newIndex >= 0 ? newIndex : 0;

        } else {

            currentIndex = 0;
        }

        // Display photo
        showPhoto();

    } catch (error) {

        console.error("Slideshow error:", error);

        emptyMessage.style.display = "block";
        emptyMessage.textContent =
            "Unable to load photos. Please try again.";

    }
}


// Full screen mode
function toggleFullscreen() {

    if (!document.fullscreenElement) {

        document.documentElement.requestFullscreen()
            .catch(error => {
                console.error("Fullscreen error:", error);
            });

    } else {

        document.exitFullscreen();
    }
}


// Load photos when page opens
loadPhotos();


// Change photo every 5 seconds
setInterval(nextPhoto, 5000);


// Check for new photos every 10 seconds
setInterval(loadPhotos, 10000);
