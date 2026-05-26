from groq import Groq
from dotenv import load_dotenv

import os
import json


# =========================================
# LOAD ENV FILE
# =========================================

env_path = os.path.join(

    os.path.dirname(__file__),
    ".env"

)

load_dotenv(dotenv_path=env_path)


# =========================================
# GET API KEY
# =========================================

api_key = os.getenv("GROQ_API_KEY")


# =========================================
# CHECK API KEY
# =========================================

if not api_key:

    raise ValueError(

        "GROQ_API_KEY not found in .env file"

    )


# =========================================
# GROQ CLIENT
# =========================================

client = Groq(

    api_key=api_key

)


# =========================================
# AI REQUIREMENT EXTRACTION
# =========================================

def extract_requirements(user_prompt):

    system_prompt = """

    You are an AI website planning assistant.

    Analyze the user prompt carefully.

    Extract website requirements.

    Return ONLY valid JSON.

    JSON format:
    {
    "website_type": "",
    "theme": "",
    "colors": [],
    "business_name": "",
    "tagline": "",
    "sections": [],

    "layout_style": "",
    "animation_style": "",
    "hero_style": "",
    "card_style": "",
    "navbar_style": ""
}

    Example:

    User:
    Create futuristic AI startup website

    Output:
    {
    "website_type": "gym",
    "theme": "futuristic",
    "colors": ["red", "black", "orange"],
    "business_name": "Titan Fitness",
    "tagline": "Push Beyond Limits",

    "sections": [
    "hero",
    "programs",
    "trainers",
    "pricing",
    "testimonials",
    "contact"
    ],

    "layout_style": "split-screen",

    "animation_style": "parallax",

    "hero_style": "3d",

    "card_style": "glassmorphism",

    "navbar_style": "floating"
}

    """

    try:

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "system",
                    "content": system_prompt
                },

                {
                    "role": "user",
                    "content": user_prompt
                }

            ],

            temperature=0.3

        )

        content = response.choices[0].message.content

        print("\nAI RESPONSE:")
        print(content)

        # =========================================
        # REMOVE MARKDOWN JSON BLOCKS
        # =========================================

        content = content.replace(

            "```json",
            ""

        )

        content = content.replace(

            "```",
            ""

        )

        content = content.strip()

        # =========================================
        # CONVERT JSON
        # =========================================

        data = json.loads(content)

        return data

    except Exception as e:

        return {

            "error": str(e)

        }


# =========================================
# TEST
# =========================================

if __name__ == "__main__":

    prompt = (

        "Create futuristic AI startup website "
        "with pricing, testimonials and features"

    )

    result = extract_requirements(prompt)

    print("\nFINAL OUTPUT:")
    print(result)