// api.js - Foundify API Configuration
const API_CONFIG = {
    BASE_URL: 'http://10.252.153.215:5000/api',
    ENDPOINTS: {
        AUTH: {
            SIGNUP: '/auth/signup',
            LOGIN: '/auth/login',
            ME: '/auth/me'
        },
        LOST_ITEMS: '/lost-items',
        FOUND_ITEMS: '/found-items',
        SEARCH: '/search/matches',
        USERS: '/users'
    }
};

// Helper function to build full URLs
function getApiUrl(endpoint) {
    return `${API_CONFIG.BASE_URL}${endpoint}`;
}

// User management (define this FIRST)
const userManager = {
    saveUser(userData, token) {
        localStorage.setItem('foundifyCurrentUser', JSON.stringify({
            ...userData,
            isLoggedIn: true,
            token: token
        }));
    },

    getCurrentUser() {
        const userData = localStorage.getItem('foundifyCurrentUser');
        return userData ? JSON.parse(userData) : null;
    },

    logout() {
        localStorage.removeItem('foundifyCurrentUser');
        window.location.href = 'index.html';
    },

    isAuthenticated() {
        const user = this.getCurrentUser();
        return !!(user && user.isLoggedIn && user.token);
    }
};

// Auth functions
const authAPI = {
    async signup(userData) {
        try {
            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.AUTH.SIGNUP), {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(userData)
            });
            
            if (!response.ok) {
                throw new Error(`Signup failed: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Signup error:', error);
            throw error;
        }
    },

    async login(credentials) {
        try {
            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.AUTH.LOGIN), {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(credentials)
            });
            
            if (!response.ok) {
                throw new Error(`Login failed: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Login error:', error);
            throw error;
        }
    },

    async getCurrentUser() {
        try {
            const user = userManager.getCurrentUser();
            if (!user || !user.token) return null;

            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.AUTH.ME), {
                method: 'GET',
                headers: {
                    'Authorization': `Bearer ${user.token}`,
                    'Content-Type': 'application/json'
                }
            });
            
            if (!response.ok) {
                throw new Error(`Failed to get user: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Get current user error:', error);
            throw error;
        }
    }
};

// Item functions
const itemsAPI = {
    async reportLost(itemData) {
        try {
            const user = userManager.getCurrentUser();
            if (!user) throw new Error('Not authenticated');

            const formData = new FormData();
            formData.append('title', itemData.title);
            formData.append('description', itemData.description);
            formData.append('category', itemData.category);
            formData.append('location_lost', itemData.location);
            if (itemData.image) {
                formData.append('image', itemData.image);
            }

            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.LOST_ITEMS), {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${user.token}`
                },
                body: formData
            });
            
            if (!response.ok) {
                throw new Error(`Failed to report lost item: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Report lost item error:', error);
            throw error;
        }
    },

    async reportFound(itemData) {
        try {
            const user = userManager.getCurrentUser();
            if (!user) throw new Error('Not authenticated');

            const formData = new FormData();
            formData.append('title', itemData.title);
            formData.append('description', itemData.description);
            formData.append('category', itemData.category);
            formData.append('location_found', itemData.location);
            if (itemData.image) {
                formData.append('image', itemData.image);
            }

            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.FOUND_ITEMS), {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${user.token}`
                },
                body: formData
            });
            
            if (!response.ok) {
                throw new Error(`Failed to report found item: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Report found item error:', error);
            throw error;
        }
    },

    async searchMatches(searchData) {
        try {
            const user = userManager.getCurrentUser();
            const headers = user ? { 'Authorization': `Bearer ${user.token}` } : {};

            const formData = new FormData();
            if (searchData.image) {
                formData.append('image', searchData.image);
            }
            if (searchData.category) {
                formData.append('category', searchData.category);
            }

            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.SEARCH), {
                method: 'POST',
                headers: headers,
                body: formData
            });
            
            if (!response.ok) {
                throw new Error(`Search failed: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Search matches error:', error);
            throw error;
        }
    },

    async getLostItems() {
        try {
            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.LOST_ITEMS));
            
            if (!response.ok) {
                throw new Error(`Failed to get lost items: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Get lost items error:', error);
            throw error;
        }
    },

    async getFoundItems() {
        try {
            const response = await fetch(getApiUrl(API_CONFIG.ENDPOINTS.FOUND_ITEMS));
            
            if (!response.ok) {
                throw new Error(`Failed to get found items: ${response.statusText}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Get found items error:', error);
            throw error;
        }
    }
};

// Make functions globally available
window.authAPI = authAPI;
window.itemsAPI = itemsAPI;
window.userManager = userManager;
window.getApiUrl = getApiUrl;

console.log('Foundify API loaded successfully');