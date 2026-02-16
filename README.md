# AI Income Tax Advisor 🇮🇳

An intelligent Income Tax planning and calculation application designed for Indian taxpayers. This tool helps you calculate your tax liability under both Old and New Regimes, compares them visually, and provides personalized tax-saving strategies using advanced AI models.

## 🌟 Features

*   **Dual Regime Calculation**: Instantly calculates income tax under both the Old and New Tax Regimes (FY 2024-25).
*   **Smart Comparison**: Automatically identifies the best regime for you to maximize savings.
*   **Visual Analytics**:
    *   **Regime Comparison Chart**: Side-by-side bar chart comparison of tax liabilities.
    *   **Tax Breakdown**: Detailed visualization of how your tax is computed (Basic Tax, Cess, Surcharge, etc.).
*   **AI-Powered Advice**:
    *   Generates personalized tax-saving strategies based on your income, deductions, and state.
    *   Supports multiple AI providers (OpenRouter, SambaNova).
*   **Modern UI**: Built with a responsive, glassmorphism-inspired design using Tailwind CSS and Framer Motion.

## 🛠️ Tech Stack

### Frontend
*   **React 19**: Core UI library.
*   **Vite**: Fast build tool and development server.
*   **Tailwind CSS 4**: Utility-first styling with modern features.
*   **Framer Motion**: Smooth animations and transitions.
*   **Recharts**: Interactive data visualization charts.
*   **Lucide React**: Beautiful, consistent icons.

### Backend
*   **FastAPI**: High-performance Python web framework for building APIs.
*   **Pydantic**: Data validation and settings management.
*   **HTTPX**: Async HTTP client for interacting with AI APIs.
*   **Python-Dotenv**: Environment configuration management.

### AI Integration
*   Flexible LLM Service Layer supporting distinct providers:
    *   **OpenRouter**
    *   **SambaNova**

## 🚀 Getting Started

Follow these steps to set up the project locally.

### Prerequisites
*   Node.js (v18 or higher)
*   Python (v3.9 or higher)
*   Git

### 1. Clone the Repository
```bash
git clone <repository_url>
cd part1_AI_IncomeTax_Advisor
```

### 2. Backend Setup
Navigate to the backend directory and set up the Python environment.

```bash
cd backend

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Environment Variables**:
Create a `.env` file in the `backend` directory with your API keys:

```env
# backend/.env

# OpenRouter API Key
OPENROUTER_API_KEY=your_openrouter_key_here

# SambaNova API Key (Optional)
SAMBANOVA_API_KEY=your_sambanova_key_here
```

**Run the Backend Server**:
```bash
uvicorn app.main:app --reload
```
The backend API will start at `http://localhost:8000`.

### 3. Frontend Setup
Open a new terminal and navigate to the frontend directory.

```bash
cd frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```
The frontend will start at `http://localhost:5173` (or similar).

## 📖 Usage

1.  Open the application in your browser.
2.  Enter your financial details (Gross Income, Deductions, etc.).
3.  Click **"Calculate Tax"**.
4.  View the detailed breakdown and charts showing which regime saves you more money.
5.  In the **Expert AI Strategy** panel (right/bottom), select an AI provider/model and click **"Generate AI Strategy"** to get personalized tips on how to save more tax.

## 📄 License

This project is licensed under the MIT License.
