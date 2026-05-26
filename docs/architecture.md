# System Architecture: AI Website Generator

This document outlines the technical architecture and data flow of the AI Website Generator.

## 🏗️ High-Level Architecture

The system follows a modular event-driven architecture triggered by incoming messages from WhatsApp. It integrates multiple external services (Twilio, Groq, Netlify) to provide a seamless end-to-end experience.

### Component Overview

1.  **Entry Point (WhatsApp Webhook)**
    - Built using **Flask**.
    - Receives `POST` requests from Twilio when a user sends a message.
    - Handles both text and media (audio) inputs.

2.  **Input Processing Pipeline**
    - **Translator (`utils/translator.py`)**: Detects and translates non-English prompts to English using `deep-translator`.
    - **Voice Processor (`voice/voice_processor.py`)**: Downloads `.ogg` audio files from Twilio, converts them to `.wav` using `pydub`, and transcribes them using `SpeechRecognition`.

3.  **AI Intelligence Layer (`ai/ai_processor.py`)**
    - Utilizes the **Groq API** to process the refined prompt.
    - Extracts structured requirements including:
        - `business_name`
        - `website_type` (e.g., gym, restaurant, portfolio)
        - `tagline`
        - `theme` (colors, styles)
        - `sections` (list of components to include)

4.  **Generation Engine (`generator/`)**
    - **Website Generator (`website_generator.py`)**: The main orchestrator of the generation process.
    - **Dynamic Generator (`dynamic_generator.py`)**: Contains functions to generate specific HTML/Tailwind components (Heroes, Features, Pricing, etc.).
    - **Theme Manager (`theme_manager.py`)**: Manages color schemes and styling based on the website type.
    - Produces a self-contained `index.html` file in a unique project directory within `generated_sites/`.

5.  **Deployment System**
    - Uses the **Netlify CLI** to deploy the generated project folder.
    - Captures the production URL from the deployment output.

6.  **Notification System**
    - Uses the **Twilio Client** to send a success message back to the user's WhatsApp number with the live URL and a feature summary.

## 🔄 Data Flow

1.  **User** sends a message ("Build a bakery website") to the WhatsApp Bot.
2.  **Twilio** forwards the message to the `/webhook` endpoint.
3.  **Flask App** triggers the processing pipeline:
    - *Optional*: Translation/Voice transcription.
4.  **Groq AI** parses the intent and returns a JSON of requirements.
5.  **Generator** builds the HTML string using template components and requirements.
6.  **FileSystem** saves the `index.html`.
7.  **Netlify CLI** uploads the site and provides a URL.
8.  **Twilio** sends the URL back to the **User**.

## 🛠️ Design Decisions

-   **Tailwind CSS**: Chosen for its utility-first approach, allowing for highly customizable and modern-looking components without needing complex CSS files.
-   **Threading**: The generation and deployment process is handled in a background thread to allow the Flask app to respond immediately to Twilio, preventing timeout errors.
-   **Template-Based Component Generation**: Instead of pure LLM-generated HTML (which can be flaky), the system uses pre-designed high-quality Tailwind components that are dynamically customized by the AI.

## 🚀 Future Roadmap

-   **Multi-page Support**: Expanding from single-page landers to full multi-page sites.
-   **Image Generation**: Integration with DALL-E or Stable Diffusion for custom brand imagery.
-   **User Dashboard**: A web interface to manage and edit generated sites.
-   **Domain Mapping**: Allowing users to connect custom domains via the WhatsApp interface.
