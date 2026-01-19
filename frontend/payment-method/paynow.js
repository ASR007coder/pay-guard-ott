// 1. Get Plan Data from URL
const urlParams = new URLSearchParams(window.location.search);
const amount = urlParams.get('amount');
const plan = urlParams.get('plan');

document.getElementById('final-amount').innerText = `₹${amount || 0}`;

let selectedMethod = "";

// 2. Select Method Logic
function selectMethod(methodId) {
    selectedMethod = methodId;
    
    // UI Update: Clear previous selection
    document.querySelectorAll('.method-card').forEach(card => card.classList.remove('selected'));
    
    // UI Update: Highlight current
    const selectedCard = document.querySelector(`input#${methodId}`).closest('.method-card');
    selectedCard.classList.add('selected');
    document.querySelector(`input#${methodId}`).checked = true;

    // Enable Button
    document.getElementById('final-pay-btn').disabled = false;
}

// 3. Final API Execution
async function executePayment() {
    const btn = document.getElementById('final-pay-btn');
    const token = localStorage.getItem("token");
    const user = JSON.parse(localStorage.getItem("currentUser"));
    const idempotencyKey = self.crypto.randomUUID();

    btn.disabled = true;
    btn.innerText = "Processing " + selectedMethod.toUpperCase() + "...";

    try {
        const response = await fetch("http://127.0.0.1:8000/pay", {
            method: "POST",
            headers: { 
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}` 
            },
            body: JSON.stringify({ 
                amount: parseFloat(amount),
                user_id: user.user_id, 
                plan_name: plan,
                payment_method: selectedMethod, // New Field
                idempotency_key: idempotencyKey 
            })
        });

        const data = await response.json();

        if (response.ok && data.status === "SUCCESS") {
            user.has_paid = true;
            localStorage.setItem("currentUser", JSON.stringify(user));
            window.location.href = `../success/success.html?tid=${data.transaction_id}`;
        } else {
            window.location.href = `../failure/failure.html?error=${data.status || 'FAILED'}`;
        }
    } catch (error) {
        alert("Payment Gateway Error");
        btn.disabled = false;
        btn.innerText = "Pay Now";
    }
}