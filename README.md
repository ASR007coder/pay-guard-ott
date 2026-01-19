# Simple Web OTT Platform 🎬

A modular full-stack streaming application with a primary focus on **secure and resilient payment processing architecture**.

## 🛠️ Key Technical Focus: Payment Logic
* **Idempotency Protection:** Prevents duplicate transactions using unique UUID keys generated per session.
* **JWT Authentication:** Secure backend communication via Bearer tokens.
* **Multi-Step Checkout:** Decoupled flow for Plan Selection and Payment Method execution.
* **Stateful Redirection:** URL-parameter driven checkout to ensure reliable data handoff.

## 📂 Project Structure
* `/login` & `/signup`: User authentication.
* `/pay`: Plan selection (Monthly/Half-Yearly/Yearly).
* `/payment-method`: Gateway simulation (UPI, Card, NetBanking).
* `/content`: Protected premium streaming area.

## 🚀 How to Run

### 1. Backend (FastAPI)
1. Ensure you have Python installed.
2. Install dependencies
3. Start the server:
   ```bash
   uvicorn main:app --reload