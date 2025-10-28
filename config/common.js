// common.js - Common functions for all pages

// Initialize page with user state
function initializePage() {
    const user = userManager.getCurrentUser();
    updateNavigation(user);
    
    // Check if user needs to be logged in for this page
    if (window.requiresAuth && !user) {
        window.location.href = 'login.html';
        return false;
    }
    
    return user;
}

// Update navigation based on login state
function updateNavigation(user) {
    const loginLink = document.querySelector('a[href="login.html"]');
    const profileLink = document.querySelector('a[href="profile.html"]');
    const reportLink = document.querySelector('a[href="report.html"]');
    
    if (user) {
        // User is logged in
        if (loginLink) {
            loginLink.textContent = 'Logout';
            loginLink.href = '#';
            loginLink.onclick = () => {
                userManager.logout();
                return false;
            };
        }
        if (profileLink) profileLink.style.display = 'block';
        if (reportLink) reportLink.style.display = 'block';
    } else {
        // User is not logged in
        if (profileLink) profileLink.style.display = 'none';
        if (reportLink) reportLink.style.display = 'none';
    }
}

// Show message to user
function showMessage(message, type = 'info', duration = 5000) {
    // Create message element
    const messageEl = document.createElement('div');
    
    // Determine background color based on type
    let backgroundColor;
    switch(type) {
        case 'success':
            backgroundColor = '#27ae60';
            break;
        case 'error':
            backgroundColor = '#e74c3c';
            break;
        case 'info':
        default:
            backgroundColor = '#3498db';
            break;
    }
    
    messageEl.innerHTML = `
        <div style="position: fixed; top: 20px; right: 20px; padding: 15px 20px; border-radius: 8px; 
                   color: white; z-index: 10000; font-weight: 500; max-width: 300px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                   background: ${backgroundColor};">
            ${message}
        </div>
    `;
    
    document.body.appendChild(messageEl);
    
    // Remove after duration
    setTimeout(() => {
        if (messageEl.parentNode) {
            messageEl.remove();
        }
    }, duration);
}

// Form validation
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function validatePassword(password) {
    return password.length >= 6;
}

function validatePhone(phone) {
    const re = /^[\+]?[1-9][\d]{0,15}$/;
    return re.test(phone.replace(/[\s\-\(\)]/g, ''));
}

// Loading state for buttons
function setLoading(button, isLoading) {
    const originalText = button.getAttribute('data-original-text') || button.innerHTML;
    
    if (isLoading) {
        button.setAttribute('data-original-text', originalText);
        button.disabled = true;
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
    } else {
        button.disabled = false;
        button.innerHTML = originalText;
    }
}

// Format date for display
function formatDate(dateString) {
    const options = { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    return new Date(dateString).toLocaleDateString(undefined, options);
}

// Get item icon based on category
function getItemIcon(category) {
    const icons = {
        'electronics': 'mobile-alt',
        'clothing': 'tshirt',
        'documents': 'file-alt',
        'jewelry': 'gem',
        'bags': 'briefcase',
        'keys': 'key',
        'books': 'book',
        'sports': 'basketball-ball',
        'other': 'question-circle'
    };
    return icons[category] || icons.other;
}

// Format category name
function formatCategory(category) {
    if (!category) return 'Other';
    return category.charAt(0).toUpperCase() + category.slice(1).replace(/_/g, ' ');
}

// Make functions globally available
window.initializePage = initializePage;
window.updateNavigation = updateNavigation;
window.showMessage = showMessage;
window.validateEmail = validateEmail;
window.validatePassword = validatePassword;
window.validatePhone = validatePhone;
window.setLoading = setLoading;
window.formatDate = formatDate;
window.getItemIcon = getItemIcon;
window.formatCategory = formatCategory;

console.log('Common functions loaded successfully');