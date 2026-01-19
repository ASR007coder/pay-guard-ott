// Generate a unique key for this session to prevent double-charging
const idempotencyKey = self.crypto.randomUUID();
let currentPlan = { name: "", amount: 0 };

/**
 * confirmPlan
 * Refactored to redirect immediately to the dedicated 
 * payment-method module instead of toggling UI elements.
 */
function confirmPlan(name, price) {
    // 1. Audit Log (Senior Best Practice)
    console.log(`Plan selected: ${name} (₹${price})`);
    
    // 2. Pre-routing Session Validation
    // Better to catch an expired session here than on the final payment page
    const token = localStorage.getItem("token");
    const user = localStorage.getItem("currentUser");

    if (!token || !user) {
        alert("Session expired. Please login again to continue.");
        window.location.href = "../login/login.html";
        return;
    }

    // 3. Construct URL with Search Parameters
    // We use the URLSearchParams API to ensure plan names with spaces are encoded correctly
    const queryParams = new URLSearchParams({
        plan: name,
        amount: price
    }).toString();

    // 4. Handoff to the Payment Execution module
    const targetUrl = `../payment-method/paynow.html?${queryParams}`;
    window.location.href = targetUrl;
}

/** * Note: showPlans() and processPayment() have been deprecated.
 * The 'currentPlan' and 'idempotencyKey' variables are now handled 
 * within the paynow.js logic to maintain a fresh transaction state.
 */

function showPlans() {
    document.getElementById('plan-selection').classList.remove('hidden');
    document.getElementById('checkout-section').classList.add('hidden');
}

async function processPayment() {
    const btn = document.getElementById('pay-btn');
    const token = localStorage.getItem("token");
    const user = JSON.parse(localStorage.getItem("currentUser"));

    if (!token || !user) {
        alert("Session expired. Please login again.");
        window.location.href = "../login/login.html";
        return;
    }

    btn.disabled = true;
    btn.innerText = "Verifying Transaction...";

    try {
        const response = await fetch("http://127.0.0.1:8000/pay", {
            method: "POST",
            headers: { 
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}` 
            },
            body: JSON.stringify({ 
                amount: currentPlan.amount,
                user_id: user.user_id, 
                plan_name: currentPlan.name,
                idempotency_key: idempotencyKey 
            })
        });

        const data = await response.json();

        if (response.ok && data.status === "SUCCESS") {
            // Update local session status
            user.has_paid = true;
            localStorage.setItem("currentUser", JSON.stringify(user));
            
            // Success redirect
            window.location.href = `../success/success.html?tid=${data.transaction_id}`;
        } else {
            // Failure redirect
            window.location.href = `../failure/failure.html?error=${data.status || 'DECLINED'}`;
        }
    } catch (error) {
        console.error("Payment API Error:", error);
        alert("Network Error. Your card was not charged.");
        btn.disabled = false;
        btn.innerText = "Try Again";
    }
}