document.getElementById('login-form').onsubmit = async (e) => {
    e.preventDefault();
    console.log("Button clicked! Form submission started."); // DEBUG 1

    const loginBtn = document.getElementById('login-btn');
    const identifier = document.getElementById('identifier').value;
    const password = document.getElementById('password').value;

    loginBtn.disabled = true;
    loginBtn.innerText = "Connecting...";

    try {
        console.log("Attempting to connect to backend..."); // DEBUG 2
        const resp = await fetch("http://127.0.0.1:8000/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ identifier, password })
        });

        const data = await resp.json();
        console.log("Server Response:", data); // DEBUG 3

        if (resp.ok) {
            localStorage.setItem("token", data.access_token);
            localStorage.setItem("currentUser", JSON.stringify({
                user_id: data.user_id,
                username: data.username,
                has_paid: data.has_paid
            }));

            // Check where we are going
            if (data.has_paid) {
                console.log("Redirecting to Content...");
                window.location.href = "../content/content.html";
            } else {
                console.log("Redirecting to Pay...");
                window.location.href = "../pay/pay.html"; 
            }
        } else {
            alert("Error: " + (data.detail || "Invalid login"));
            loginBtn.disabled = false;
            loginBtn.innerText = "Sign In";
        }
    } catch (error) {
        console.error("CRITICAL ERROR:", error);
        alert("Cannot reach the backend. Is your FastAPI running on port 8000?");
        loginBtn.disabled = false;
        loginBtn.innerText = "Sign In";
    }
};