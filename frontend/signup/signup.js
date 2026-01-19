// 1. Real-time Username Preview Logic
const lnameInput = document.getElementById('lname');
const previewSpan = document.getElementById('u-preview');

lnameInput.addEventListener('input', () => {
    const val = lnameInput.value.trim().toLowerCase();
    previewSpan.innerText = val ? `@${val}${Math.floor(Math.random() * 99)}` : "@...";
});

// 2. Form Submission Logic
document.getElementById('signup-form').onsubmit = async (e) => {
    e.preventDefault();
    const btn = document.getElementById('signup-btn');

    // Frontend Validations
    const pass = document.getElementById('pass').value;
    const confirmPass = document.getElementById('confirm_pass').value;

    if (pass !== confirmPass) {
        alert("🚨 Passwords do not match!");
        return;
    }

    if (pass.length < 6) {
        alert("🚨 Password must be at least 6 characters.");
        return;
    }

    // Prepare Payload
    const userData = {
        first_name: document.getElementById('fname').value,
        last_name: lnameInput.value,
        phone: document.getElementById('phone').value,
        age: parseInt(document.getElementById('age').value),
        password: pass
    };

    // UI Feedback
    btn.disabled = true;
    btn.innerText = "Creating Account...";

    try {
        const resp = await fetch("http://127.0.0.1:8000/signup", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(userData)
        });

        const data = await resp.json();

        if (resp.ok) {
            alert(`✅ Welcome to Loom, ${userData.first_name}!\nYour system-generated username is: ${data.username}`);
            window.location.href = "../login/login.html";
        } else {
            alert("❌ Signup Error: " + (data.detail || "Something went wrong"));
            btn.disabled = false;
            btn.innerText = "Create Account";
        }
    } catch (err) {
        console.error("Signup Crash:", err);
        alert("📡 Server connection failed. Is the Backend running?");
        btn.disabled = false;
        btn.innerText = "Create Account";
    }
};