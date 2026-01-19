document.addEventListener('DOMContentLoaded', () => {
    // 1. Check if user is logged in
    const token = localStorage.getItem('token');
    const userStr = localStorage.getItem('currentUser');
    
    if (!token || !userStr) {
        window.location.href = "../login/login.html";
        return;
    }

    const user = JSON.parse(userStr);

    // 2. Check if user has paid
    if (!user.has_paid) {
        alert("Active subscription required to view content.");
        window.location.href = "../pay/pay.html";
        return;
    }

    // 3. Populate Welcome Message
    document.getElementById('welcome-msg').innerText = `Hello, ${user.username}`;
});

function logout() {
    // Clear the specific session but keep the global theme if needed
    localStorage.removeItem("token");
    localStorage.removeItem("currentUser");
    
    // Redirect to landing page
    window.location.href = "../index.html";
}