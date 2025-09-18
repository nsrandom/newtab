// Global variable to store quotes data
let quotesData = null;

// Get the h2 element where we will display the time
const timeElement = document.getElementById('current-time');

// Function to load quotes data from quotes.json
async function loadQuotesData() {
    try {
        const response = await fetch('quotes.json');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        quotesData = await response.json();
        console.log(`Quotes data (${Object.keys(quotesData).length} entries) loaded successfully`);
    } catch (error) {
        console.error('Error loading quotes data:', error);
        quotesData = null;
    }
}

// Function to get a random quote for the current time
function getRandomQuoteForCurrentTime() {
    if (!quotesData) {
        return null;
    }
    
    const now = new Date();
    const hours = now.getHours();
    const minutes = now.getMinutes();
    const timeKey = `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}`;
    
    if (quotesData[timeKey] && quotesData[timeKey].length > 0) {
        const quotes = quotesData[timeKey];
        const randomIndex = Math.floor(Math.random() * quotes.length);
        return quotes[randomIndex];
    }
    
    return null;
}

// Function to update the time
function updateTime() {
    const quoteData = getRandomQuoteForCurrentTime();
    if (quoteData) {
        timeElement.innerHTML = quoteData.html;
    } else {
        const now = new Date();
        // Format the time to be readable (e.g., 3:15:30 PM)
        const formattedTime = now.toLocaleTimeString('en-US');
        timeElement.textContent = formattedTime;
    }
}

// Initialize the application
async function initializeApp() {
    // Load quotes data first
    await loadQuotesData();
    
    // Update the time immediately when the page loads
    updateTime();
    
    // Then, update the time every second (1000 milliseconds)
    setInterval(updateTime, 10000);
}

// Start the application when the page loads
initializeApp();
