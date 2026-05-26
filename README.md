# AI Website Generator

An intelligent backend system that generates fully-functional, responsive, and modern websites from natural language prompts received via WhatsApp.

## 🚀 Overview

This project leverages AI to transform simple text or voice descriptions into professional websites. Users can interact with a WhatsApp bot, providing their requirements in multiple languages. The system processes the input, extracts key business details, generates a Tailwind CSS-powered website, and deploys it instantly to Netlify.

## ✨ Features

- **WhatsApp Integration**: Seamless interaction via Twilio's WhatsApp API.
- **Voice-to-Website**: Support for voice messages, transcribed and processed automatically.
- **Multilingual Support**: Users can prompt in various languages (English, Telugu, Hindi, Malayalam, Tamil, etc.), which are translated into English for processing.
- **AI-Driven Extraction**: Uses Groq LLM to identify business names, taglines, themes, and required website sections.
- **Dynamic Generation**: Tailor-made components (Hero, About, Features, Pricing, Testimonials, etc.) based on the project type (Gym, Restaurant, Startup, Portfolio, etc.).
- **Automated Deployment**: One-click (or rather, zero-click) deployment to Netlify with the live URL sent back to the user.
- **Modern UI**: Generated sites use Tailwind CSS and Poppins typography for a premium look.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **AI**: Groq (LLM), Twilio (Messaging), Netlify CLI (Deployment)
- **Audio Processing**: SpeechRecognition, Pydub
- **Frontend Generation**: HTML5, Tailwind CSS
- **APIs**: Twilio WhatsApp API, Netlify API, Groq API

## 📂 Project Structure

```text
## 📂 Project Structure

```text

internship-task/
├── assets/               # Images, screenshots, and static assets
├── backend/              # Environment configuration and generated websites
│   ├── .env
│   └── generated_sites/
│
├── docs/                 # Project documentation and architecture
│
├── src/
│   ├── ai/               # AI processing and prompt understanding
│   ├── generator/        # Dynamic website generation modules
│   ├── voice/            # Voice-to-text processing
│   ├── whatsapp/         # Flask server and WhatsApp webhook handler
│   ├── deployment/       # Deployment workflow and Netlify integration
│   └── utils/            # Translation and helper utilities
│
├── templates/            # HTML templates and reusable layouts
├── README.md             # Project documentation
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables example
└── .gitignore            # Ignored files and folders

```

## ⚙️ Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Set up Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements
   ```

4. **Environment Variables**:
   Create a `.env` file in the root directory and add your credentials:
   ```env
   GROQ_API_KEY=your_groq_key
   TWILIO_ACCOUNT_SID=your_twilio_sid
   TWILIO_AUTH_TOKEN=your_twilio_token
   TWILIO_NUMBER=whatsapp:+your_twilio_number
   NETLIFY_AUTH_TOKEN=your_netlify_token
   ```

5. **Run the Application**:
   ```bash
   python src/whatsapp/webhook_handler.py
   ```

For a detailed look at the system design, check out the [Architecture Document](docs/architecture.md).

