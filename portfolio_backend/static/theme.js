// Global Theme Toggle Functionality
function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme') || 'dark';
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    document.body.className = newTheme === 'dark' ? 'dark-mode' : '';
    localStorage.setItem('theme', newTheme);
    
    // Update all theme toggle buttons
    const toggleButtons = document.querySelectorAll('.theme-toggle');
    toggleButtons.forEach(btn => {
        btn.textContent = newTheme === 'dark' ? 'Light Mode' : 'Dark Mode';
        btn.style.background = newTheme === 'dark' ? '#333' : '#fff';
        btn.style.color = newTheme === 'dark' ? 'white' : 'black';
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
        btn.textContent = savedTheme === 'dark' ? 'Light Mode' : 'Dark Mode';
        btn.style.background = savedTheme === 'dark' ? '#333' : '#fff';
        btn.style.color = savedTheme === 'dark' ? 'white' : 'black';
        btn.style.padding = '0.5rem 1rem';
        btn.style.borderRadius = '20px';
        btn.style.cursor = 'pointer';
        btn.style.marginLeft = '1rem';
        btn.onclick = toggleTheme;
    });
}

// Run on DOM load
document.addEventListener('DOMContentLoaded', initTheme);