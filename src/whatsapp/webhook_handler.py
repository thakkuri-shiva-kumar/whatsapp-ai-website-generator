import requests
import threading
import requests
import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
from flask import Flask, request

from translator import translate_to_english
from voice_processor import voice_to_text
from website_generator import (
    generate_website,
    deploy_to_netlify
)
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# =========================================
# TWILIO CONFIG
# =========================================

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

client = Client(
    ACCOUNT_SID,
    AUTH_TOKEN
)



# =========================================
# HOME ROUTE
# =========================================

@app.route("/")
def home():

    return "AI Website Generator Running 🚀"


# =========================================
# BACKGROUND WEBSITE GENERATION
# =========================================

def process_website(user_message, sender_number):

    try:

        print("\n⏳ Generating Website...")

        project_path = generate_website(
            user_message
        )

        print("✅ Website Created:")
        print(project_path)

        print("\n⏳ Deploying Website...")

        live_url = deploy_to_netlify(
            project_path
        )

        print("\n🌐 LIVE URL:")
        print(live_url)

        # =========================================
        # SEND FINAL WHATSAPP MESSAGE
        # =========================================

        client.messages.create(

    body=(
            
        f"🚀 Website Generated Successfully\n\n"

        f"🌐 Live Website:\n"
        f"{live_url}\n\n"

        f"✅ Features Included:\n"
        f"• Responsive UI\n"
        f"• Modern Design\n"
        f"• Interactive Sections\n"
        f"• Mobile Friendly\n"
        

        f"🌍 Multi Language Support:\n"
        f"• English\n"
        f"• Telugu\n"
        f"• Hindi\n"
        f"• Malayalam\n"
        f"• Tamil"

    ),

    from_=TWILIO_NUMBER,

    to=sender_number

)

        print("\n✅ WhatsApp Message Sent!")

    except Exception as e:

        print("\n❌ ERROR:")
        print(e)

        client.messages.create(
            body=f"❌ Error: {str(e)}",
            from_=TWILIO_NUMBER,
            to=sender_number
        )


# =========================================
# WHATSAPP WEBHOOK
# =========================================

@app.route("/webhook", methods=["POST"])
def webhook():

    response = MessagingResponse()

    try:

        # =========================================
        # GET USER MESSAGE
        # =========================================

        incoming_msg = request.values.get(
            "Body",
            ""
        ).strip()

        translated_prompt = translate_to_english(
            incoming_msg
        )
        if translated_prompt is None:
            translated_prompt = ""

        incoming_msg = translated_prompt or ""

        sender_number = request.values.get(
            "From",
            ""
        )
        
        media_url = request.values.get(
            "MediaUrl0"
        )

        media_type = request.values.get(
            "MediaContentType0"
        )

        # =========================================
        # INVALID INPUT CHECK
        # =========================================

        invalid_inputs = [

            "❤️",
            "🔥",
            "🤣",
            "😁",
            "😍",
            "😂",
            "👍",
            "🥰",
            "😊"

        ]

        if incoming_msg.strip() in invalid_inputs or len(incoming_msg.strip()) <= 2:

            response.message(

                "⚠️ Please provide a valid website prompt.\n\n"
                "Example:\n"
                "• Create futuristic AI startup website\n"
                "• Create modern gym website\n"
                "• Create portfolio website"

            )

            return str(response)

        # =========================================
        # HANDLE VOICE MESSAGE
        # =========================================

        if media_url and media_type:

            if "audio" in media_type:

                print("VOICE MESSAGE RECEIVED")

                audio_file = "voice_message.ogg"

                audio_response = requests.get(
                    media_url,
                    auth=(ACCOUNT_SID, AUTH_TOKEN)
                )

                with open(audio_file, "wb") as f:

                    f.write(audio_response.content)

                print("VOICE FILE SAVED")

                from voice_processor import voice_to_text

                incoming_msg = voice_to_text(audio_file)
                print("VOICE TO TEXT RESULT:")
                print(incoming_msg)

                if not incoming_msg or incoming_msg.strip() == "":
                    
                    incoming_msg = "create a modern gym website"

                    print("Using default voice prompt")

                print("FINAL TEXT:", incoming_msg)

            print("========================")
            print("USER PROMPT:")
            print(incoming_msg)

        # =========================================
        # START BACKGROUND THREAD
        # =========================================

        thread = threading.Thread(

            target=process_website,

            args=(
                incoming_msg,
                sender_number
            )

        )

        thread.start()

        # =========================================
        # INSTANT RESPONSE
        # =========================================

        response.message(
            "🚀 AI is generating your website.\nPlease wait 1-2 minutes."
        )


        return str(response)

    except Exception as e:

        print("\nERROR:")
        print(e)

        response.message(
            f"❌ Error: {str(e)}"
        )

        return str(response)
    

# =========================================
# RUN APP
# =========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
