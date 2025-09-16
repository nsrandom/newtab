// Get the h2 element where we will display the time
const timeElement = document.getElementById('current-time');

// Function to update the time
function updateTime() {
    const now = new Date();
    // Format the time to be readable (e.g., 3:15:30 PM)
    const formattedTime = now.toLocaleTimeString('en-US');
    timeElement.textContent = formattedTime;
}

// Update the time immediately when the page loads
updateTime();

// Then, update the time every second (1000 milliseconds)
setInterval(updateTime, 1000);
