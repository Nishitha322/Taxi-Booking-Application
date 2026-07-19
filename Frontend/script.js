const API_BASE = 'http://127.0.0.1:8000';

// Global API Request Helper
async function apiFetch(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint.startsWith('/') ? '' : '/'}${endpoint}`;
    
    // Set headers
    const headers = {
        'Content-Type': 'application/json',
        ...(options.headers || {})
    };
    
    // Configure request options
    const config = {
        ...options,
        headers
    };
    
    if (options.body && typeof options.body === 'object') {
        config.body = JSON.stringify(options.body);
    }
    
    try {
        const response = await fetch(url, config);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || data.detail || 'Something went wrong');
        }
        
        return data;
    } catch (error) {
        console.error(`API Error on ${endpoint}:`, error);
        showToast(error.message, 'danger');
        throw error;
    }
}

// Session State Management
function getCurrentUser() {
    const userStr = localStorage.getItem('currentUser');
    return userStr ? JSON.parse(userStr) : null;
}

function setCurrentUser(user, role) {
    localStorage.setItem('currentUser', JSON.stringify({ ...user, role }));
}

function logout() {
    localStorage.removeItem('currentUser');
    showToast('Logged out successfully', 'info');
    setTimeout(() => {
        window.location.href = 'login.html';
    }, 1000);
}

// Route Guard
function checkAuth(allowedRoles = []) {
    const user = getCurrentUser();
    
    if (!user) {
        window.location.href = 'login.html';
        return null;
    }
    
    if (allowedRoles.length > 0 && !allowedRoles.includes(user.role)) {
        showToast('Access Denied: Unauthorized role', 'danger');
        setTimeout(() => {
            if (user.role === 'customer') window.location.href = 'customer_dashboard.html';
            else if (user.role === 'driver') window.location.href = 'driver_dashboard.html';
            else if (user.role === 'admin') window.location.href = 'admin_dashboard.html';
            else window.location.href = 'index.html';
        }, 1500);
        return null;
    }
    
    return user;
}

// Toast Notifications Helper
function showToast(message, type = 'info') {
    // Check if container exists, if not create
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.style.position = 'fixed';
        container.style.bottom = '2rem';
        container.style.right = '2rem';
        container.style.zIndex = '9999';
        container.style.display = 'flex';
        container.style.flexDirection = 'column';
        container.style.gap = '0.5rem';
        document.body.appendChild(container);
    }
    
    const toast = document.createElement('div');
    toast.className = `toast-message`;
    toast.style.background = 'var(--bg-main)';
    toast.style.color = 'var(--text-main)';
    
    let borderClr = 'var(--info)';
    if (type === 'success') borderClr = 'var(--success)';
    if (type === 'danger') borderClr = 'var(--danger)';
    if (type === 'warning') borderClr = 'var(--warning)';
    
    toast.style.borderLeft = `4px solid ${borderClr}`;
    toast.style.padding = '1rem 1.5rem';
    toast.style.borderRadius = '8px';
    toast.style.boxShadow = '0 10px 30px rgba(0,0,0,0.5)';
    toast.style.borderTop = '1px solid var(--border-color)';
    toast.style.borderRight = '1px solid var(--border-color)';
    toast.style.borderBottom = '1px solid var(--border-color)';
    toast.style.minWidth = '280px';
    toast.style.fontFamily = 'var(--font-body)';
    toast.style.fontSize = '0.9rem';
    toast.style.fontWeight = '600';
    toast.style.display = 'flex';
    toast.style.justifyContent = 'space-between';
    toast.style.alignItems = 'center';
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(20px)';
    toast.style.transition = 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
    
    toast.innerHTML = `
        <span>${message}</span>
        <button style="background:transparent;border:none;color:var(--text-muted);cursor:pointer;font-size:1.1rem;margin-left:1rem;">&times;</button>
    `;
    
    container.appendChild(toast);
    
    // Trigger transition
    setTimeout(() => {
        toast.style.opacity = '1';
        toast.style.transform = 'translateY(0)';
    }, 10);
    
    const closeBtn = toast.querySelector('button');
    closeBtn.onclick = () => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(20px)';
        setTimeout(() => toast.remove(), 300);
    };
    
    // Auto remove
    setTimeout(() => {
        if (toast.parentNode) {
            toast.style.opacity = '0';
            toast.style.transform = 'translateY(20px)';
            setTimeout(() => toast.remove(), 300);
        }
    }, 4000);
}

// Generate Common Navigation Bar
function initNavbar() {
    const container = document.getElementById('navbar-container');
    if (!container) return;
    
    const user = getCurrentUser();
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    
    let linksHTML = '';
    let actionHTML = '';
    
    if (user) {
        if (user.role === 'customer') {
            linksHTML = `
                <li><a href="index.html" class="${currentPath === 'index.html' ? 'active' : ''}">Home</a></li>
                <li><a href="booking.html" class="${currentPath === 'booking.html' ? 'active' : ''}">Book Ride</a></li>
                <li><a href="customer_dashboard.html" class="${currentPath === 'customer_dashboard.html' ? 'active' : ''}">Dashboard</a></li>
                <li><a href="ride_history.html" class="${currentPath === 'ride_history.html' ? 'active' : ''}">Ride History</a></li>
            `;
            actionHTML = `
                <div class="nav-user">
                    <span class="user-badge">Customer: ${user.full_name.split(' ')[0]}</span>
                    <button class="logout-btn" onclick="logout()">Logout</button>
                </div>
            `;
        } else if (user.role === 'driver') {
            linksHTML = `
                <li><a href="driver_dashboard.html" class="${currentPath === 'driver_dashboard.html' ? 'active' : ''}">Dashboard</a></li>
                <li><a href="drivers.html" class="${currentPath === 'drivers.html' ? 'active' : ''}">Profile & Vehicle</a></li>
            `;
            actionHTML = `
                <div class="nav-user">
                    <span class="user-badge" style="color:var(--primary)">Driver: ${user.driver_name.split(' ')[0]}</span>
                    <button class="logout-btn" onclick="logout()">Logout</button>
                </div>
            `;
        } else if (user.role === 'admin') {
            linksHTML = `
                <li><a href="admin_dashboard.html" class="${currentPath === 'admin_dashboard.html' ? 'active' : ''}">Admin Control Room</a></li>
            `;
            actionHTML = `
                <div class="nav-user">
                    <span class="user-badge" style="color:var(--success)">Admin</span>
                    <button class="logout-btn" onclick="logout()">Logout</button>
                </div>
            `;
        }
    } else {
        linksHTML = `
            <li><a href="index.html" class="${currentPath === 'index.html' ? 'active' : ''}">Home</a></li>
        `;
        actionHTML = `
            <a href="login.html" class="btn-nav-login">Sign In</a>
        `;
    }
    
    container.innerHTML = `
        <nav class="navbar">
            <a href="index.html" class="logo">
                <span>Cab</span>Go
            </a>
            <ul class="nav-links">
                ${linksHTML}
            </ul>
            <div class="nav-actions">
                ${actionHTML}
            </div>
        </nav>
    `;
}

// Auto Init on Page Load
document.addEventListener('DOMContentLoaded', () => {
    initNavbar();
});
