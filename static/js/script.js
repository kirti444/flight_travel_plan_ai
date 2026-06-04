// ============================================================================
// AI Travel Planning System - Frontend JavaScript
// ============================================================================

// ============================================================================
// INITIALIZATION
// ============================================================================

document.addEventListener('DOMContentLoaded', function() {
    loadDestinations();
    setupEventListeners();
});

// ============================================================================
// EVENT LISTENERS
// ============================================================================

function setupEventListeners() {
    // Allow Enter key to submit in textarea
    document.getElementById('travelQuery').addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && e.ctrlKey) {
            planTrip();
        }
    });
}

// ============================================================================
// MAIN FUNCTIONS
// ============================================================================

async function loadDestinations() {
    try {
        const response = await fetch('/api/sample-destinations');
        const data = await response.json();
        
        const destinationsList = document.getElementById('destinationsList');
        destinationsList.innerHTML = '';
        
        data.destinations.forEach(dest => {
            const btn = document.createElement('button');
            btn.className = 'destination-btn';
            btn.innerHTML = `<strong>${dest.emoji} ${dest.name}</strong><br><small>${dest.description}</small>`;
            btn.onclick = () => {
                document.getElementById('travelQuery').value = dest.suggestion;
                document.getElementById('travelQuery').focus();
            };
            destinationsList.appendChild(btn);
        });
    } catch (error) {
        console.error('Error loading destinations:', error);
    }
}

async function planTrip() {
    const query = document.getElementById('travelQuery').value.trim();
    
    if (!query) {
        showError('Please enter a travel request');
        return;
    }
    
    // Hide empty state and show loading
    document.getElementById('emptyState').style.display = 'none';
    document.getElementById('resultsContainer').style.display = 'none';
    document.getElementById('loadingState').style.display = 'block';
    
    // Reset error state
    hideError();
    
    // Simulate progress
    simulateProgress();
    
    try {
        const response = await fetch('/api/plan-trip', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ query: query })
        });
        
        const data = await response.json();
        
        if (!response.ok || !data.success) {
            throw new Error(data.error || 'Failed to generate travel plan');
        }
        
        // Process and display results
        displayResults(data.data);
        
    } catch (error) {
        console.error('Error:', error);
        showError(error.message);
    } finally {
        document.getElementById('loadingState').style.display = 'none';
    }
}

function displayResults(data) {
    const agents = data.agents;
    
    // Display flights
    if (agents.flights && agents.flights.status === 'success') {
        document.getElementById('flightsContent').innerHTML = `
            <div class="result-text">
                ${formatText(agents.flights.data)}
            </div>
        `;
    }
    
    // Display hotels
    if (agents.hotels && agents.hotels.status === 'success') {
        document.getElementById('hotelsContent').innerHTML = `
            <div class="result-text">
                ${formatText(agents.hotels.data)}
            </div>
        `;
    }
    
    // Display itinerary
    if (agents.itinerary && agents.itinerary.status === 'success') {
        document.getElementById('itineraryContent').innerHTML = `
            <div class="result-text">
                ${formatText(agents.itinerary.data)}
            </div>
        `;
    }
    
    // Display final plan
    if (agents.final_plan && agents.final_plan.status === 'success') {
        document.getElementById('finalContent').innerHTML = `
            <div class="result-text">
                ${formatText(agents.final_plan.data)}
            </div>
        `;
    }
    
    // Show results
    document.getElementById('resultsContainer').style.display = 'block';
    document.getElementById('emptyState').style.display = 'none';
    
    // Scroll to results
    setTimeout(() => {
        document.getElementById('resultsContainer').scrollIntoView({ behavior: 'smooth' });
    }, 100);
}

function formatText(text) {
    if (!text) return '<p>No data available</p>';
    
    // Convert newlines to <br>
    let formatted = text.replace(/\n/g, '<br>');
    
    // Add paragraph breaks for double line breaks
    formatted = formatted.replace(/<br><br>/g, '</p><p>');
    formatted = `<p>${formatted}</p>`;
    
    // Style numbered lists
    formatted = formatted.replace(/(\d+)\.\s*\*\*([^*]+)\*\*/g, '<strong>$1. $2</strong>');
    formatted = formatted.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    
    // Style bullet points
    formatted = formatted.replace(/[-•]\s+/g, '<li>');
    
    return formatted;
}

function clearForm() {
    document.getElementById('travelQuery').value = '';
    document.getElementById('resultsContainer').style.display = 'none';
    document.getElementById('emptyState').style.display = 'block';
    document.getElementById('travelQuery').focus();
    hideError();
}

function showError(message) {
    const errorState = document.getElementById('errorState');
    const errorMessage = document.getElementById('errorMessage');
    errorMessage.textContent = message;
    errorState.style.display = 'block';
}

function hideError() {
    document.getElementById('errorState').style.display = 'none';
}

function downloadPlan() {
    const query = document.getElementById('travelQuery').value;
    const timestamp = new Date().toLocaleString();
    
    let content = `AI TRAVEL PLAN\n`;
    content += `=====================================\n\n`;
    content += `Query: ${query}\n`;
    content += `Generated: ${timestamp}\n\n`;
    
    // Add flights
    const flightsText = document.getElementById('flightsContent').innerText;
    content += `FLIGHTS\n-------------------------------------\n${flightsText}\n\n`;
    
    // Add hotels
    const hotelsText = document.getElementById('hotelsContent').innerText;
    content += `HOTELS\n-------------------------------------\n${hotelsText}\n\n`;
    
    // Add itinerary
    const itineraryText = document.getElementById('itineraryContent').innerText;
    content += `ITINERARY\n-------------------------------------\n${itineraryText}\n\n`;
    
    // Add final plan
    const finalText = document.getElementById('finalContent').innerText;
    content += `FINAL PLAN\n-------------------------------------\n${finalText}\n`;
    
    // Create download
    const element = document.createElement('a');
    element.setAttribute('href', 'data:text/plain;charset=utf-8,' + encodeURIComponent(content));
    element.setAttribute('download', `travel-plan-${Date.now()}.txt`);
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
}

function scrollTo(sectionId) {
    const element = document.getElementById(sectionId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

function simulateProgress() {
    const progressFill = document.getElementById('progressFill');
    let width = 0;
    const interval = setInterval(() => {
        width += Math.random() * 30;
        if (width > 90) width = 90;
        progressFill.style.width = width + '%';
        
        // Stop after 5 seconds or when complete
        if (width >= 100) {
            clearInterval(interval);
        }
    }, 500);
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

// Add smooth scroll behavior
function smoothScroll(element) {
    element.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}

// Format API response for display
function formatResponse(response) {
    return response
        .replace(/\n\n/g, '</p><p>')
        .replace(/\n/g, '<br>')
        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
        .replace(/###\s+([^\n]+)/g, '<h4>$1</h4>');
}

// Add animation on scroll
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, {
    threshold: 0.1
});

// Observe all cards
document.addEventListener('DOMContentLoaded', () => {
    const cards = document.querySelectorAll('.feature-card, .agent-card, .result-card');
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'all 0.5s ease-out';
        observer.observe(card);
    });
});

// ============================================================================
// KEYBOARD SHORTCUTS
// ============================================================================

document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to submit
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const textarea = document.activeElement;
        if (textarea === document.getElementById('travelQuery')) {
            planTrip();
        }
    }
    
    // Escape to clear error
    if (e.key === 'Escape') {
        hideError();
    }
});

// ============================================================================
// PERFORMANCE OPTIMIZATIONS
// ============================================================================

// Lazy load images
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.add('fade-in');
                observer.unobserve(img);
            }
        });
    });

    document.querySelectorAll('img[data-src]').forEach(img => imageObserver.observe(img));
}

// Service worker registration for offline support (optional)
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/static/js/sw.js').catch(err => {
        // Service worker not available
    });
}

console.log('✈️ AI Travel Planning System - UI Initialized');
