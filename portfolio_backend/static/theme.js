// Global Theme Toggle Functionality
function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', newTheme);
    document.body.className = newTheme === 'dark' ? 'dark-mode' : '';
    localStorage.setItem('theme', newTheme);
    
    // Update all theme toggle buttons on the page
    const toggleButtons = document.querySelectorAll('.theme-toggle');
    toggleButtons.forEach(btn => {
        btn.innerHTML = `<span onclick="toggleTheme()" style="background: #333; color: white; padding: 0.5rem 1rem; border-radius: 20px; cursor: pointer;">${newTheme === 'dark' ? 'Light Mode' : 'Dark Mode'}</span>`;
    });
}

// Initialize theme on page load
function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', savedTheme);
    document.body.className = savedTheme === 'dark' ? 'dark-mode' : '';
    
    // Update all theme toggle buttons
    const toggleButtons = document.querySelectorAll('.theme-toggle');
    toggleButtons.forEach(btn => {
        btn.innerHTML = `<span onclick="toggleTheme()" style="background: #333; color: white; padding: 0.5rem 1rem; border-radius: 20px; cursor: pointer;">${savedTheme === 'dark' ? 'Light Mode' : 'Dark Mode'}</span>`;
    });
}

// Run on DOM load
document.addEventListener('DOMContentLoaded', initTheme);