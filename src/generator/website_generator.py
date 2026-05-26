import os
import time
import subprocess
from ai_processor import extract_requirements
from theme_manager import get_theme
import random

from dynamic_generator import (

    
    generate_gym_hero,
    generate_restaurant_hero,
    generate_about,
    generate_portfolio_hero,
    generate_skills_section,
    generate_features,
    generate_premium_footer,
    generate_stats,
    generate_pricing,
    generate_testimonials,
    generate_contact,
    generate_trusted_companies,
    generate_hero_3d,
    generate_hero_glass,
    generate_projects,
    generate_menu,
    generate_features_grid,
    generate_features_horizontal,
    generate_gallery
    

)

# =========================================
# CREATE GENERATED SITES FOLDER
# =========================================

BASE_FOLDER = "generated_sites"

os.makedirs(BASE_FOLDER, exist_ok=True)


# =========================================
# GENERATE PROJECT NAME
# =========================================

def generate_project_name(user_prompt):

    text = user_prompt.lower()

    if "restaurant" in text or "food" in text:
        template = "restaurant"

    elif "gym" in text or "fitness" in text:
        template = "gym"

    elif "startup" in text or "saas" in text or "ai" in text:
        template = "startup"

    elif "bakery" in text:
        template = "bakery"

    elif "portfolio" in text:
        template = "portfolio"

    else:
        template = "website"

    timestamp = str(int(time.time()))

    return f"{template}_{timestamp}", template


# =========================================
# MAIN WEBSITE GENERATOR
# =========================================

def generate_website(user_prompt):

    # =========================================
    # AI REQUIREMENT EXTRACTION
    # =========================================

    requirements = extract_requirements(
        user_prompt
    )

    

    print("\n🤖 AI REQUIREMENTS:")
    print(requirements)

    # =========================================
    # EXTRACT AI DATA
    # =========================================

    sections = requirements.get(
        "sections",
        []
    )

    # REMOVE HERO TEMPORARILY

    if "hero" in sections:

        sections.remove("hero")

    # RANDOMIZE REMAINING SECTIONS

    random.shuffle(sections)

    # ADD HERO BACK TO FIRST

    sections.insert(0, "hero")

    website_type = requirements.get(
        "website_type",
        "website"
    )

    theme = get_theme(
    website_type
    )

    default_names = [

        "NovaX AI",
        "PulseForge",
        "Zenith Labs",
        "Iron Beast Gym",
        "FitCore",
        "Aura Restaurant",
        "SkyLine Tech",
        "QuantumX",
        "NextGen Studio",
        "Elite Fitness",
        "CyberNova",
        "VisionCraft",
        "UrbanBites",
        "Velocity AI",
        "PrimeEdge"

    ]

    business_name = requirements.get(

        "business_name",

        random.choice(default_names)

    )

    if not business_name.strip():

        business_name = random.choice(
            default_names
        )

    # =========================================
    # DEFAULT TAGLINES
    # =========================================

    default_taglines = [

        "Building the future with AI innovation",

        "Transforming ideas into digital experiences",

        "Premium solutions for modern businesses",

        "Elevate your business with smart technology",

        "Designed for performance and growth",

        "Innovation meets creativity",

        "Experience next generation digital transformation",

        "Powerful solutions for ambitious brands"

    ]

    tagline = requirements.get(

        "tagline",

        random.choice(default_taglines)

    )

    if not tagline.strip():

        tagline = random.choice(
            default_taglines
        )

    # =========================================
# GET THEME
# =========================================

    theme = get_theme(
    website_type
)

    # =========================================
    # CREATE PROJECT FOLDER
    # =========================================

    timestamp = str(int(time.time()))

    folder_name = (
        f"{website_type}_{timestamp}"
    )

    project_path = os.path.join(
        BASE_FOLDER,
        folder_name
    )

    os.makedirs(
        project_path,
        exist_ok=True
    )
# =========================================
        # =========================================
    # DYNAMIC SECTION GENERATION
    # =========================================

    body_content = ""

    # =========================================
    # HERO STYLE
    # =========================================

    hero_style = requirements.get(

        "hero_style",

        random.choice([

            "3d",

            "glassmorphism"

        ])

    )

    # =========================================
    # DYNAMIC HERO SECTION
    # =========================================

    if website_type == "portfolio":

        body_content += generate_portfolio_hero(

            business_name,

            tagline,

            theme

        )

        body_content += generate_skills_section(
            theme
        )

    elif website_type == "gym":

        body_content += generate_gym_hero(

            business_name,

            tagline,

            theme

        )

    elif website_type == "restaurant":

        body_content += generate_restaurant_hero(

            business_name,

            tagline,

            theme

        )

    elif website_type == "startup":

        if hero_style == "3d":

            body_content += generate_hero_3d(

                business_name,

                tagline,

                theme

            )

        elif hero_style == "glassmorphism":

            body_content += generate_hero_glass(

                business_name,

                tagline,

                theme

            )

        else:

            body_content += generate_hero_3d(

                business_name,

                tagline,

                theme

            )

    else:

        body_content += generate_hero_glass(

            business_name,

            tagline,

            theme

        )

    # =========================================
    # ABOUT
    # =========================================

    if "about" in sections:

        body_content += generate_about(
            theme
        )

    # =========================================
    # MENU
    # =========================================

    if "menu" in sections:

        body_content += generate_menu(
            theme
        )

    # =========================================
    # GALLERY
    # =========================================

    if "gallery" in sections:

        body_content += generate_gallery(
            theme
        )

    # =========================================
    # TESTIMONIALS
    # =========================================

    if "testimonials" in sections:

        body_content += generate_testimonials(
            theme
        )

    # =========================================
    # FEATURES
    # =========================================

    if "features" in sections:

        feature_layout = random.choice([

            "grid",

            "horizontal"

        ])

        if feature_layout == "grid":

            body_content += generate_features_grid(
                theme
            )

        else:

            body_content += generate_features_horizontal(
                theme
            )
    # =========================================
    # PRICING
    # =========================================

    if "pricing" in sections:

        body_content += generate_pricing(
            theme
        )

    # =========================================
    # PROJECTS
    # =========================================

    if "projects" in sections:

        body_content += generate_projects(
            theme
        )

    # =========================================
    # CONTACT
    # =========================================

    # =========================================
# CONTACT
# =========================================

    if "contact" in sections:

        body_content += generate_contact(
            theme
        )

    # =========================================
    # PREMIUM FOOTER
    # =========================================

    body_content += generate_premium_footer(
        theme
    )

    # =========================================
    # FINAL HTML
    # =========================================

    html_code = f"""
<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta
name="viewport"
content="width=device-width, initial-scale=1.0">

<title>
AI Generated Website
</title>

<script src="https://cdn.tailwindcss.com"></script>

<link rel="preconnect"
href="https://fonts.googleapis.com">

<link rel="preconnect"
href="https://fonts.gstatic.com"
crossorigin>

<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap"
rel="stylesheet">

<style>

*{{
margin:0;
padding:0;
box-sizing:border-box;
}}

html{{
scroll-behavior:smooth;
}}

body{{
font-family:'Poppins',sans-serif;
overflow-x:hidden;
background:black;
}}

::-webkit-scrollbar{{
width:10px;
}}

::-webkit-scrollbar-thumb{{
background:#888;
border-radius:20px;
}}

</style>

</head>

<body>

{body_content}

</body>

</html>
"""

    # =========================================
    # SAVE HTML
    # =========================================

    html_path = os.path.join(
        project_path,
        "index.html"
    )

    with open(
        html_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html_code)

    return project_path


# =========================================
# DEPLOY TO NETLIFY
# =========================================

def deploy_to_netlify(project_path):

    try:

        deploy_command = [

        r"C:\Users\Thakkuri shiva kumar\AppData\Roaming\npm\netlify.cmd",

        "deploy",

        "--prod",

        "--dir",

        project_path,

        "--site",

        "7e61ebe6-6c71-4dc5-b70b-2c8142e3b466"
]

        result = subprocess.run(
            deploy_command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8"
        )

        # =========================================
        # PRINT OUTPUT
        # =========================================

        print(result.stdout)
        print(result.stderr)

        # =========================================
        # EXTRACT LIVE URL
        # =========================================

        live_url = None

        all_output = result.stdout + result.stderr

        for line in all_output.splitlines():

            print(line)

            if "Production URL:" in line:

                live_url = line.split(
                    "Production URL:"
                )[-1].strip()

                live_url = live_url.replace(
                    "<",
                    ""
                ).replace(
                    ">",
                    ""
                ).strip()

                break

        return live_url

    except Exception as e:

        print("DEPLOY ERROR:", e)

        return None


# =========================================
# RESTAURANT TEMPLATE
# =========================================

def restaurant_template():

    return """
<!DOCTYPE html>
<html>

<head>
<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">

<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
<style>

html{
scroll-behavior:smooth;
}

</style>

<title>Restaurant Website</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<script src="https://cdn.tailwindcss.com"></script>

<style>

body{
background:#0f172a;
color:white;
font-family:sans-serif;
overflow-x:hidden;
}

.hero{
height:100vh;
display:flex;
justify-content:center;
align-items:center;
flex-direction:column;
background:linear-gradient(to right,#ff512f,#dd2476);
text-align:center;
padding:20px;
}

.card{
transition:0.4s;
}

.card:hover{
transform:translateY(-10px);
}

</style>

</head>

<body>

<nav class="flex justify-between items-center p-6 bg-black">

<h1 class="text-4xl font-bold text-orange-400">
Foodies
</h1>

<div class="space-x-6 text-lg">
<a href="#">Home</a>
<a href="#">Menu</a>
<a href="#">About</a>
<a href="#">Contact</a>
</div>

</nav>

<section class="hero">

<h1 class="text-7xl font-bold mb-6">
Delicious Food Experience 
</h1>

<p class="text-2xl mb-8">
Taste the best dishes in the city
</p>

<button class="bg-white text-black px-8 py-4 rounded-xl text-xl font-bold hover:scale-110 transition">
Book Table
</button>

</section>
<script>

AOS.init({

    duration: 1500,

    once: false

});

</script>

</body>

</html>
"""


# =========================================
# GYM TEMPLATE
# =========================================

def gym_template():

    return """
<!DOCTYPE html>
<html>

<head>

<title>Gym Website</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<script src="https://cdn.tailwindcss.com"></script>

<style>

body{
background:black;
color:white;
font-family:sans-serif;
overflow-x:hidden;
}

.hero{
height:100vh;
display:flex;
justify-content:center;
align-items:center;
flex-direction:column;
background:linear-gradient(to right,#141e30,#243b55);
text-align:center;
padding:20px;
}

</style>

</head>

<body>

<nav class="flex justify-between p-6 bg-black">

<h1 class="text-4xl font-bold text-red-500">
FIT-X
</h1>

<div class="space-x-6 text-lg">
<a href="#">Home</a>
<a href="#">Programs</a>
<a href="#">Pricing</a>
</div>

</nav>

<section class="hero">

<h1 class="text-7xl font-bold mb-6">
Train Hard 💪
</h1>

<p class="text-2xl mb-8">
Transform your body and mind
</p>

<button class="bg-red-500 px-8 py-4 rounded-xl text-xl font-bold hover:scale-110 transition">
Join Now
</button>

</section>

</body>

</html>
"""


# =========================================
# STARTUP TEMPLATE
# =========================================

def startup_template():

    return """
<!DOCTYPE html>
<html>

<head>

<title>AI Startup</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<script src="https://cdn.tailwindcss.com"></script>

<style>

body{
background:#020617;
color:white;
font-family:sans-serif;
overflow-x:hidden;
}

.hero{
height:100vh;
display:flex;
justify-content:center;
align-items:center;
flex-direction:column;
background:linear-gradient(to right,#000428,#004e92);
text-align:center;
padding:20px;
}

</style>

</head>

<body>

<nav class="flex justify-between p-6 bg-black">

<h1 class="text-4xl font-bold text-cyan-400">
Nova AI
</h1>

<div class="space-x-6 text-lg">
<a href="#">Features</a>
<a href="#">Pricing</a>
<a href="#">Contact</a>
</div>

</nav>

<section class="hero">

<h1 class="text-7xl font-bold mb-6">
Future AI Startup 
</h1>

<p class="text-2xl mb-8">
Build powerful AI products faster
</p>

<button class="bg-cyan-400 text-black px-8 py-4 rounded-xl text-xl font-bold hover:scale-110 transition">
Get Started
</button>

</section>

</body>

</html>
"""


# =========================================
# BAKERY TEMPLATE
# =========================================

def bakery_template():

    return """
<!DOCTYPE html>
<html>

<head>

<title>Bakery Website</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<script src="https://cdn.tailwindcss.com"></script>

</head>

<body class="bg-pink-100">

<section class="h-screen flex flex-col justify-center items-center bg-gradient-to-r from-pink-300 to-pink-500 text-center">

<h1 class="text-7xl font-bold text-white mb-6">
Fresh Bakery 🥐
</h1>

<p class="text-2xl text-white">
Fresh cakes and pastries everyday
</p>

</section>

</body>

</html>
"""


# =========================================
# PORTFOLIO TEMPLATE
# =========================================

def portfolio_template():

    return """
<!DOCTYPE html>
<html>

<head>

<title>Portfolio Website</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<script src="https://cdn.tailwindcss.com"></script>

</head>

<body class="bg-slate-950 text-white">

<section class="h-screen flex flex-col justify-center items-center text-center bg-gradient-to-r from-slate-900 to-slate-700">

<h1 class="text-7xl font-bold mb-6">
Full Stack Developer 🚀
</h1>

<p class="text-2xl">
Building modern AI powered applications
</p>

</section>

</body>

</html>
"""


# =========================================
# DEFAULT TEMPLATE
# =========================================

def default_template():

    return """
<!DOCTYPE html>
<html>

<head>

<title>Modern Website</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<script src="https://cdn.tailwindcss.com"></script>

</head>

<body class="bg-black text-white flex justify-center items-center h-screen">

<h1 class="text-6xl font-bold">
Modern AI Website 🚀
</h1>

</body>

</html>
"""


# =========================================
# RUN
# =========================================

if __name__ == "__main__":

    user_prompt = input("Enter Website Prompt: ")

    print("\n⏳ Generating Website...")

    project_path = generate_website(user_prompt)

    print("✅ Website Created:", project_path)

    print("\n⏳ Deploying Website...")

    live_url = deploy_to_netlify(project_path)

    if live_url:

        print("\n🌐 LIVE URL:", live_url)

    else:

        print("\n❌ Deployment Failed")
