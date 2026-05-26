# =========================================
# THEME ENGINE
# =========================================

def get_theme_colors(theme):

    themes = {

        "futuristic": {

            "background":

            "bg-gradient-to-br from-cyan-100 via-white to-purple-100",

            "text":
            "text-cyan-700",

            "card":
            "backdrop-blur-xl bg-white/30 border border-white/30 shadow-2xl",

            "button":
            "bg-gradient-to-r from-cyan-500 to-purple-500 text-white"
        },

        "luxury dark": {

            "background":
            "bg-gradient-to-br from-yellow-50 via-white to-orange-100",

            "text":
            "text-yellow-700",

            "card":
            "backdrop-blur-xl bg-white/30 border border-white/30 shadow-2xl",

            "button":
            "bg-gradient-to-r from-yellow-500 to-orange-500 text-white"
        },

        "minimal": {

            "background":
            "bg-gradient-to-br from-gray-50 via-white to-blue-50",

            "text":
            "text-gray-900",

            "card":
            "backdrop-blur-xl bg-white/40 border border-white/30 shadow-2xl",

            "button":
            "bg-gradient-to-r from-black to-gray-700 text-white"
        }
    }

    return themes.get(
        theme,
        themes["minimal"]
    )


# =========================================
# HERO SECTION
# =========================================

def generate_startup_hero(

        business_name,
        tagline,
        theme

    ):

        return f"""

    <section class="relative overflow-hidden min-h-screen flex items-center {theme['background']}">

    <!-- BLUR BLOBS -->

    <div class="absolute top-0 left-0 w-96 h-96 bg-cyan-300 rounded-full blur-3xl opacity-30 animate-pulse"></div>

    <div class="absolute bottom-0 right-0 w-96 h-96 bg-purple-300 rounded-full blur-3xl opacity-30 animate-pulse"></div>

    <!-- NAVBAR -->

    <nav class="absolute top-0 left-0 w-full z-50">

        <div class="max-w-7xl mx-auto flex justify-between items-center px-10 py-6">

            <h1 class="text-4xl font-black text-black">
                {business_name}
            </h1>

            <div class="flex gap-10 text-lg font-semibold text-black">

                <a
                    href="#about"
                    class="hover:text-cyan-500 hover:scale-110 transition-all duration-300"
                >
                    About
                </a>

                <a
                    href="#features"
                    class="hover:text-purple-500 hover:scale-110 transition-all duration-300"
                >
                    Features
                </a>

                <a
                    href="#pricing"
                    class="hover:text-pink-500 hover:scale-110 transition-all duration-300"
                >
                    Pricing
                </a>

                <a
                    href="#contact"
                    class="hover:text-blue-500 hover:scale-110 transition-all duration-300"
                >
                    Contact
                </a>

            </div>

        </div>

    </nav>

    <!-- HERO CONTENT -->

    <div class="max-w-7xl mx-auto grid md:grid-cols-2 gap-16 items-center px-10 py-32 relative z-10">

        <!-- LEFT -->

        <div>

            <h1 class="text-7xl md:text-8xl font-black leading-tight text-black mb-8">

                {business_name}

            </h1>

            <p class="text-2xl text-gray-700 mb-10 max-w-2xl leading-relaxed">

                {tagline}

            </p>

            <div class="flex gap-6">

                <button class="bg-gradient-to-r from-cyan-500 to-blue-600 text-white px-10 py-5 rounded-2xl text-xl font-bold hover:scale-110 hover:shadow-cyan-500/50 hover:shadow-2xl transition-all duration-500">

                    Get Started

                </button>

                <button class="bg-white/40 backdrop-blur-xl border border-white/50 text-black px-10 py-5 rounded-2xl text-xl font-bold hover:scale-110 hover:shadow-purple-400/50 hover:shadow-2xl transition-all duration-500">

                    Live Demo

                </button>

            </div>

        </div>

        <!-- RIGHT -->

        <div class="relative">

            <div class="bg-white/40 backdrop-blur-2xl border border-white/30 rounded-[40px] p-10 shadow-2xl hover:scale-105 transition-all duration-500">

                <h2 class="text-5xl font-black text-black mb-10">

                    AI Dashboard

                </h2>

                <div class="space-y-8">

                    <div>

                        <div class="flex justify-between mb-3 text-lg font-semibold">

                            <span>AI Processing</span>
                            <span>92%</span>

                        </div>

                        <div class="w-full h-5 bg-gray-200 rounded-full overflow-hidden">

                            <div class="h-full w-[92%] bg-gradient-to-r from-cyan-400 to-purple-500 rounded-full"></div>

                        </div>

                    </div>

                    <div>

                        <div class="flex justify-between mb-3 text-lg font-semibold">

                            <span>Automation</span>
                            <span>88%</span>

                        </div>

                        <div class="w-full h-5 bg-gray-200 rounded-full overflow-hidden">

                            <div class="h-full w-[88%] bg-gradient-to-r from-pink-400 to-purple-500 rounded-full"></div>

                        </div>

                    </div>

                    <div>

                        <div class="flex justify-between mb-3 text-lg font-semibold">

                            <span>Cloud Sync</span>
                            <span>96%</span>

                        </div>

                        <div class="w-full h-5 bg-gray-200 rounded-full overflow-hidden">

                            <div class="h-full w-[96%] bg-gradient-to-r from-blue-400 to-cyan-500 rounded-full"></div>

                        </div>

                    </div>

                </div>

            </div>

        </div>

    </div>

    </section>

    """

# =========================================
# GYM HERO
# =========================================

def generate_gym_hero(

    business_name,
    tagline,
    theme

):

    return f"""

<section class="min-h-screen bg-black text-white relative overflow-hidden">

<div class="absolute inset-0 bg-gradient-to-r from-red-900 via-black to-red-700 opacity-80"></div>

<nav class="relative z-20 flex justify-between items-center px-16 py-8">

<h1 class="text-4xl font-extrabold tracking-wide">
{business_name}
</h1>

<div class="flex gap-10 text-lg font-medium">

<a href="#" class="hover:text-red-400 transition-all duration-300">
Home
</a>

<a href="#" class="hover:text-red-400 transition-all duration-300">
Programs
</a>

<a href="#" class="hover:text-red-400 transition-all duration-300">
Trainers
</a>

<a href="#" class="hover:text-red-400 transition-all duration-300">
Contact
</a>

</div>

</nav>

<div class="relative z-20 flex flex-col justify-center items-center text-center px-10 py-32">

<h1 class="text-8xl font-black leading-tight max-w-5xl mb-10">
Train Beyond Limits
</h1>

<p class="text-2xl text-gray-300 max-w-2xl mb-10">
{tagline}
</p>

<button class="bg-red-500 hover:bg-red-600 hover:scale-110 transition-all duration-500 px-10 py-5 rounded-full text-xl font-bold shadow-2xl">
Join Fitness Club
</button>

</div>

</section>

"""

# =========================================
# RESTAURANT HERO
# =========================================

def generate_restaurant_hero(

    business_name,
    tagline,
    theme

):

    return f"""

<section class="min-h-screen bg-gradient-to-br from-yellow-50 via-orange-100 to-yellow-200 relative overflow-hidden">

<nav class="flex justify-between items-center px-16 py-8">

<h1 class="text-4xl font-black text-orange-900">
{business_name}
</h1>

<div class="flex gap-10 text-lg font-semibold text-orange-900">

<a href="#" class="hover:text-red-500 transition-all duration-300">
Home
</a>

<a href="#" class="hover:text-red-500 transition-all duration-300">
Menu
</a>

<a href="#" class="hover:text-red-500 transition-all duration-300">
Reservations
</a>

<a href="#" class="hover:text-red-500 transition-all duration-300">
Contact
</a>

</div>

</nav>

<div class="flex flex-col justify-center items-center text-center px-10 py-32">

<h1 class="text-8xl font-black leading-tight text-orange-950 max-w-5xl mb-10">
Luxury Dining Experience
</h1>

<p class="text-2xl text-orange-800 max-w-2xl mb-10">
{tagline}
</p>

<button class="bg-orange-600 text-white hover:bg-orange-700 hover:scale-110 transition-all duration-500 px-10 py-5 rounded-full text-xl font-bold shadow-2xl">
Reserve Table
</button>

</div>

</section>

"""


# =========================================
# ABOUT SECTION
# =========================================

def generate_about(theme):

    return f"""

<section id="about" class="py-32 px-10 {theme['background']}">

    <div class="max-w-6xl mx-auto bg-white/50 backdrop-blur-2xl border border-white/30 rounded-[40px] p-20 shadow-2xl hover:scale-[1.02] transition-all duration-500">

        <h2 class="text-6xl font-black text-center mb-10 text-black">

            About Us

        </h2>

        <p class="text-2xl text-center text-gray-700 max-w-4xl mx-auto leading-relaxed">

            We build premium AI-powered digital experiences with cutting-edge automation, cloud intelligence, and futuristic user experiences.

        </p>

    </div>

</section>



"""

# =========================================
# FEATURES SECTION
# =========================================

def generate_features(theme):

    return f"""

<section id="features" class="py-32 px-10 {theme['background']}">

    <div class="max-w-7xl mx-auto">

        <h2 class="text-6xl font-black text-center mb-20 text-black">

            Features

        </h2>

        <div class="grid md:grid-cols-3 gap-10">

            <div class="bg-white/40 backdrop-blur-2xl rounded-[35px] p-10 shadow-2xl hover:scale-105 transition-all duration-500">

                <h3 class="text-4xl font-black mb-6">

                    AI Automation

                </h3>

                <p class="text-xl text-gray-700">

                    Smart AI workflows for modern businesses.

                </p>

            </div>

            <div class="bg-white/40 backdrop-blur-2xl rounded-[35px] p-10 shadow-2xl hover:scale-105 transition-all duration-500">

                <h3 class="text-4xl font-black mb-6">

                    Cloud Integration

                </h3>

                <p class="text-xl text-gray-700">

                    Powerful scalable cloud infrastructure.

                </p>

            </div>

            <div class="bg-white/40 backdrop-blur-2xl rounded-[35px] p-10 shadow-2xl hover:scale-105 transition-all duration-500">

                <h3 class="text-4xl font-black mb-6">

                    Analytics

                </h3>

                <p class="text-xl text-gray-700">

                    Real-time AI-driven business insights.

                </p>

            </div>

        </div>

    </div>

</section>



"""


# =========================================
# CONTACT SECTION
# =========================================

def generate_contact(theme):

    return f"""

<section id="contact" class="py-32 px-10 {theme['background']}">

    <div class="max-w-5xl mx-auto bg-white/40 backdrop-blur-2xl rounded-[40px] p-20 shadow-2xl text-center hover:scale-[1.02] transition-all duration-500">

        <h2 class="text-6xl font-black mb-10 text-black">

            Contact Us

        </h2>

        <p class="text-2xl text-gray-700 mb-4">

            contact@example.com

        </p>

        <p class="text-xl text-gray-600">

            +91 9876543210

        </p>

    </div>

</section>



"""


# =========================================
# EMPTY FALLBACK FUNCTIONS
# =========================================

def generate_menu(theme):

    return f"""

<section class="py-28 px-8 {theme['background']}">

    <h2 class="text-5xl font-bold text-center mb-16 {theme['text']}">

        Signature Menu

    </h2>

    <div class="grid md:grid-cols-3 gap-10 max-w-7xl mx-auto">

        <!-- ITEM 1 -->
        <div class="{theme['card']} rounded-3xl p-10 hover:scale-105 transition-all duration-500 text-center">

            <div class="h-40 rounded-2xl bg-gradient-to-r from-cyan-400 to-blue-500 mb-8"></div>

            <h3 class="text-3xl font-bold mb-4">

                Italian Pizza

            </h3>

            <p class="text-gray-700 mb-6">

                Handmade premium wood-fired pizza with authentic ingredients.

            </p>

            <span class="text-2xl font-bold text-cyan-600">

                $24

            </span>

        </div>

        <!-- ITEM 2 -->
        <div class="{theme['card']} rounded-3xl p-10 hover:scale-105 transition-all duration-500 text-center">

            <div class="h-40 rounded-2xl bg-gradient-to-r from-pink-400 to-purple-500 mb-8"></div>

            <h3 class="text-3xl font-bold mb-4">

                Creamy Pasta

            </h3>

            <p class="text-gray-700 mb-6">

                Authentic creamy pasta crafted with premium Italian flavors.

            </p>

            <span class="text-2xl font-bold text-purple-600">

                $19

            </span>

        </div>

        <!-- ITEM 3 -->
        <div class="{theme['card']} rounded-3xl p-10 hover:scale-105 transition-all duration-500 text-center">

            <div class="h-40 rounded-2xl bg-gradient-to-r from-orange-400 to-red-500 mb-8"></div>

            <h3 class="text-3xl font-bold mb-4">

                Luxury Dessert

            </h3>

            <p class="text-gray-700 mb-6">

                Premium handcrafted desserts prepared fresh every day.

            </p>

            <span class="text-2xl font-bold text-pink-500">

                $14

            </span>

        </div>

    </div>

</section>

"""


# =========================================
# GALLERY SECTION
# =========================================

def generate_gallery(theme):

    return f"""

<section class="py-28 px-8 {theme['background']}">

    <h2 class="text-5xl font-bold text-center mb-16 {theme['text']}">

        Gallery

    </h2>

    <div class="grid md:grid-cols-3 gap-10 max-w-7xl mx-auto">

        <div class="h-80 rounded-3xl bg-gradient-to-r from-cyan-400 to-blue-500 shadow-2xl hover:scale-105 transition-all duration-500"></div>

        <div class="h-80 rounded-3xl bg-gradient-to-r from-pink-400 to-purple-500 shadow-2xl hover:scale-105 transition-all duration-500"></div>

        <div class="h-80 rounded-3xl bg-gradient-to-r from-orange-400 to-red-500 shadow-2xl hover:scale-105 transition-all duration-500"></div>

    </div>

</section>

"""


# =========================================
# TESTIMONIALS SECTION
# =========================================

def generate_testimonials(theme):

    return f"""

<section class="py-28 px-8 {theme['background']} overflow-hidden">

    <h2 class="text-5xl font-bold text-center mb-20 {theme['text']}">

        What Clients Say

    </h2>

    <div class="grid md:grid-cols-3 gap-10 max-w-7xl mx-auto">

        <!-- CARD 1 -->
        <div class="{theme['card']} p-10 rounded-3xl hover:scale-105 transition-all duration-500">

            <div class="flex items-center gap-4 mb-8">

                <div class="w-16 h-16 rounded-full bg-gradient-to-r from-cyan-400 to-purple-500"></div>

                <div>

                    <h3 class="text-2xl font-bold">
                        Sarah Johnson
                    </h3>

                    <p class="text-gray-600">
                        Startup Founder
                    </p>

                </div>

            </div>

            <p class="text-lg text-gray-700 leading-relaxed">

                “This AI platform completely transformed our digital workflow and productivity.”

            </p>

        </div>

        <!-- CARD 2 -->
        <div class="{theme['card']} p-10 rounded-3xl hover:scale-105 transition-all duration-500">

            <div class="flex items-center gap-4 mb-8">

                <div class="w-16 h-16 rounded-full bg-gradient-to-r from-pink-400 to-orange-400"></div>

                <div>

                    <h3 class="text-2xl font-bold">
                        Michael Lee
                    </h3>

                    <p class="text-gray-600">
                        Product Designer
                    </p>

                </div>

            </div>

            <p class="text-lg text-gray-700 leading-relaxed">

                “Modern UI, smooth experience, and incredible AI-powered features.”

            </p>

        </div>

        <!-- CARD 3 -->
        <div class="{theme['card']} p-10 rounded-3xl hover:scale-105 transition-all duration-500">

            <div class="flex items-center gap-4 mb-8">

                <div class="w-16 h-16 rounded-full bg-gradient-to-r from-yellow-400 to-red-400"></div>

                <div>

                    <h3 class="text-2xl font-bold">
                        Emily Carter
                    </h3>

                    <p class="text-gray-600">
                        Business Consultant
                    </p>

                </div>

            </div>

            <p class="text-lg text-gray-700 leading-relaxed">

                “The automation and realtime analytics helped us scale faster than ever.”

            </p>

        </div>

    </div>

</section>

"""


# =========================================
# PRICING SECTION
# =========================================

def generate_pricing(theme):

    return f"""

<section class="py-28 px-8 {theme['background']}">

    <h2 class="text-5xl font-bold text-center mb-16 {theme['text']}">

        Pricing Plans

    </h2>

    <div class="grid md:grid-cols-3 gap-10 max-w-7xl mx-auto">

        <!-- STARTER -->
        <div class="{theme['card']} p-10 rounded-3xl text-center hover:scale-105 transition-all duration-500">

            <h3 class="text-3xl font-bold mb-6 {theme['text']}">

                Starter

            </h3>

            <p class="text-6xl font-bold mb-8">

                $19

            </p>

            <ul class="space-y-4 text-gray-700 mb-10">

                <li>AI Automation</li>
                <li>Cloud Storage</li>
                <li>Basic Analytics</li>

            </ul>

            <button class="{theme['button']} px-8 py-4 rounded-2xl font-bold">

                Get Started

            </button>

        </div>

        <!-- PRO -->
        <div class="{theme['card']} p-10 rounded-3xl text-center border-4 border-cyan-400 hover:scale-105 transition-all duration-500">

            <h3 class="text-3xl font-bold mb-6 {theme['text']}">

                Pro

            </h3>

            <p class="text-6xl font-bold mb-8">

                $49

            </p>

            <ul class="space-y-4 text-gray-700 mb-10">

                <li>Advanced AI</li>
                <li>Realtime Analytics</li>
                <li>Priority Support</li>

            </ul>

            <button class="{theme['button']} px-8 py-4 rounded-2xl font-bold">

                Choose Plan

            </button>

        </div>

        <!-- ENTERPRISE -->
        <div class="{theme['card']} p-10 rounded-3xl text-center hover:scale-105 transition-all duration-500">

            <h3 class="text-3xl font-bold mb-6 {theme['text']}">

                Enterprise

            </h3>

            <p class="text-6xl font-bold mb-8">

                $99

            </p>

            <ul class="space-y-4 text-gray-700 mb-10">

                <li>Unlimited AI</li>
                <li>Dedicated Support</li>
                <li>Custom Integrations</li>

            </ul>

            <button class="{theme['button']} px-8 py-4 rounded-2xl font-bold">

                Contact Sales

            </button>

        </div>

    </div>

</section>

"""


# =========================================
# PROJECTS SECTION
# =========================================

def generate_projects(theme):

    return f"""

<section class="py-28 px-8 {theme['background']}">

    <h2 class="text-5xl font-bold text-center mb-16 {theme['text']}">

        Featured Projects

    </h2>

    <div class="grid md:grid-cols-3 gap-10 max-w-7xl mx-auto">

        <!-- PROJECT 1 -->
        <div class="{theme['card']} rounded-3xl overflow-hidden hover:scale-105 transition-all duration-500">

            <div class="h-64 bg-gradient-to-r from-cyan-400 to-blue-500"></div>

            <div class="p-8">

                <h3 class="text-3xl font-bold mb-4">

                    AI Dashboard

                </h3>

                <p class="text-gray-700 mb-6">

                    Modern analytics platform with AI insights and realtime monitoring.

                </p>

                <button class="{theme['button']} px-6 py-3 rounded-xl font-bold">

                    View Project

                </button>

            </div>

        </div>

        <!-- PROJECT 2 -->
        <div class="{theme['card']} rounded-3xl overflow-hidden hover:scale-105 transition-all duration-500">

            <div class="h-64 bg-gradient-to-r from-pink-400 to-purple-500"></div>

            <div class="p-8">

                <h3 class="text-3xl font-bold mb-4">

                    SaaS Platform

                </h3>

                <p class="text-gray-700 mb-6">

                    Cloud-based AI automation system with premium UI experience.

                </p>

                <button class="{theme['button']} px-6 py-3 rounded-xl font-bold">

                    View Project

                </button>

            </div>

        </div>

        <!-- PROJECT 3 -->
        <div class="{theme['card']} rounded-3xl overflow-hidden hover:scale-105 transition-all duration-500">

            <div class="h-64 bg-gradient-to-r from-orange-400 to-red-500"></div>

            <div class="p-8">

                <h3 class="text-3xl font-bold mb-4">

                    Creative Studio

                </h3>

                <p class="text-gray-700 mb-6">

                    Interactive digital design system with modern animations.

                </p>

                <button class="{theme['button']} px-6 py-3 rounded-xl font-bold">

                    View Project

                </button>

            </div>

        </div>

    </div>

</section>

"""


# =========================================
# TRUSTED COMPANIES SECTION
# =========================================

def generate_trusted_companies(theme):

    return f"""

<section class="py-20 px-8 {theme['background']} overflow-hidden">

    <p class="text-center text-gray-600 text-xl mb-12 tracking-widest uppercase">

        Trusted By Innovative Companies

    </p>

    <!-- LOGOS -->
    <div class="flex flex-wrap justify-center items-center gap-16 max-w-7xl mx-auto">

        <div class="{theme['card']} px-10 py-6 rounded-2xl hover:scale-110 transition-all duration-500">

            <h2 class="text-3xl font-bold text-gray-700">
                Google
            </h2>

        </div>

        <div class="{theme['card']} px-10 py-6 rounded-2xl hover:scale-110 transition-all duration-500">

            <h2 class="text-3xl font-bold text-gray-700">
                OpenAI
            </h2>

        </div>

        <div class="{theme['card']} px-10 py-6 rounded-2xl hover:scale-110 transition-all duration-500">

            <h2 class="text-3xl font-bold text-gray-700">
                Microsoft
            </h2>

        </div>

        <div class="{theme['card']} px-10 py-6 rounded-2xl hover:scale-110 transition-all duration-500">

            <h2 class="text-3xl font-bold text-gray-700">
                Amazon
            </h2>

        </div>

        <div class="{theme['card']} px-10 py-6 rounded-2xl hover:scale-110 transition-all duration-500">

            <h2 class="text-3xl font-bold text-gray-700">
                NVIDIA
            </h2>

        </div>

    </div>

</section>

"""

# =========================================
# STATS SECTION
# =========================================

def generate_stats(theme):

    return f"""

<section class="py-28 px-8 {theme['background']}">

    <div class="max-w-7xl mx-auto">

        <div class="grid md:grid-cols-4 gap-10">

            <!-- CARD 1 -->
            <div class="{theme['card']} p-10 rounded-3xl text-center hover:scale-105 transition-all duration-500">

                <h2 class="text-6xl font-bold mb-4 text-cyan-600">

                    10K+

                </h2>

                <p class="text-xl text-gray-700">

                    Active Users

                </p>

            </div>

            <!-- CARD 2 -->
            <div class="{theme['card']} p-10 rounded-3xl text-center hover:scale-105 transition-all duration-500">

                <h2 class="text-6xl font-bold mb-4 text-purple-600">

                    99%

                </h2>

                <p class="text-xl text-gray-700">

                    AI Accuracy

                </p>

            </div>

            <!-- CARD 3 -->
            <div class="{theme['card']} p-10 rounded-3xl text-center hover:scale-105 transition-all duration-500">

                <h2 class="text-6xl font-bold mb-4 text-pink-500">

                    24/7

                </h2>

                <p class="text-xl text-gray-700">

                    Automation

                </p>

            </div>

            <!-- CARD 4 -->
            <div class="{theme['card']} p-10 rounded-3xl text-center hover:scale-105 transition-all duration-500">

                <h2 class="text-6xl font-bold mb-4 text-orange-500">

                    245%

                </h2>

                <p class="text-xl text-gray-700">

                    Business Growth

                </p>

            </div>

        </div>

    </div>

</section>

"""

def generate_hero_3d(business_name, tagline, theme):

    return f"""

<section class="min-h-screen flex items-center justify-center relative overflow-hidden {theme['background']}">

    <div class="absolute w-96 h-96 bg-cyan-500/30 rounded-full blur-3xl top-10 left-10 animate-pulse"></div>

    <div class="absolute w-96 h-96 bg-purple-500/30 rounded-full blur-3xl bottom-10 right-10 animate-pulse"></div>

    <div class="grid md:grid-cols-2 gap-10 items-center max-w-7xl mx-auto px-10">

        <div data-aos="fade-right">

            <h1 class="text-7xl font-black text-white leading-tight">

                {business_name}

            </h1>

            <p class="text-2xl text-gray-300 mt-6">

                {tagline}

            </p>

            <button class="mt-10 px-8 py-4 rounded-2xl bg-cyan-400 text-black font-bold hover:scale-110 transition-all duration-700">

                Get Started

            </button>

        </div>

        <div data-aos="zoom-in">

            <div class="bg-white/10 backdrop-blur-xl p-10 rounded-3xl border border-white/20 hover:rotate-2 hover:scale-105 transition-all duration-700">

                <img src="https://images.unsplash.com/photo-1517836357463-d25dfeac3438?q=80&w=1200"

                class="rounded-2xl shadow-2xl">

            </div>

        </div>

    </div>

</section>

"""

def generate_hero_glass(business_name, tagline, theme):

    return f"""

<section class="min-h-screen flex items-center justify-center {theme['background']}">

    <div class="bg-white/10 backdrop-blur-2xl border border-white/20 p-16 rounded-[40px] shadow-2xl text-center max-w-4xl mx-auto"

    data-aos="zoom-in">

        <h1 class="text-8xl font-black text-white">

            {business_name}

        </h1>

        <p class="text-gray-300 text-2xl mt-8">

            {tagline}

        </p>

        <button class="mt-10 px-10 py-5 rounded-full bg-white text-black font-bold hover:scale-110 transition-all duration-700">

            Explore Now

        </button>

    </div>

</section>

"""
def generate_features_grid(theme):

    return f"""

<section class="py-32 px-10 {theme['background']}">

<div class="max-w-7xl mx-auto">

<h2 class="text-6xl font-black text-center mb-20 {theme['text']}">

Powerful Features

</h2>

<div class="grid md:grid-cols-3 gap-10">

<div data-aos="fade-up"
class="{theme['card']} p-10 rounded-3xl hover:scale-105 transition-all duration-700">

<h3 class="text-4xl font-bold mb-6">
AI Automation
</h3>

<p class="text-lg">
Smart AI-powered workflows.
</p>

</div>

<div data-aos="zoom-in"
class="{theme['card']} p-10 rounded-3xl hover:scale-105 transition-all duration-700">

<h3 class="text-4xl font-bold mb-6">
Realtime Analytics
</h3>

<p class="text-lg">
Live business insights instantly.
</p>

</div>

<div data-aos="fade-left"
class="{theme['card']} p-10 rounded-3xl hover:scale-105 transition-all duration-700">

<h3 class="text-4xl font-bold mb-6">
Cloud Integration
</h3>

<p class="text-lg">
Scalable cloud infrastructure.
</p>

</div>

</div>

</div>

</section>

"""
def generate_features_horizontal(theme):

    return f"""

<section class="py-32 px-10 overflow-hidden {theme['background']}">

<h2 class="text-6xl font-black text-center mb-20 {theme['text']}">

Why Choose Us

</h2>

<div class="flex flex-col gap-10 max-w-6xl mx-auto">

<div data-aos="fade-right"
class="{theme['card']} p-12 rounded-[40px] flex justify-between items-center hover:scale-[1.02] transition-all duration-700">

<div>

<h3 class="text-4xl font-black mb-4">

AI Intelligence

</h3>

<p class="text-xl">

Advanced machine learning systems.

</p>

</div>

<div class="text-7xl">
🚀
</div>

</div>

<div data-aos="fade-left"
class="{theme['card']} p-12 rounded-[40px] flex justify-between items-center hover:scale-[1.02] transition-all duration-700">

<div>

<h3 class="text-4xl font-black mb-4">

Automation

</h3>

<p class="text-xl">

End-to-end smart automation.

</p>

</div>

<div class="text-7xl">
⚡
</div>

</div>

</div>

</section>

"""

def generate_portfolio_hero(

    business_name,
    tagline,
    theme

):

    return f"""

<section class="min-h-screen flex items-center
justify-center px-10 relative overflow-hidden
{theme['background']}">

<div class="absolute w-[500px] h-[500px]
bg-cyan-500/30 rounded-full blur-3xl top-[-100px] left-[-100px] animate-pulse"></div>

<div class="absolute w-[500px] h-[500px]
bg-purple-500/30 rounded-full blur-3xl bottom-[-100px] right-[-100px] animate-pulse"></div>

<div class="max-w-7xl mx-auto
grid md:grid-cols-2 gap-20 items-center relative z-10">

<div data-aos="fade-right">

<h1 class="text-7xl md:text-8xl font-black leading-tight
{theme['heading']} mb-8">

{business_name}

</h1>

<p class="text-2xl {theme['text']} mb-10">

{tagline}

</p>

<div class="flex gap-6">

<button class="{theme['button']}
px-10 py-5 rounded-2xl text-white font-bold
hover:scale-110 transition-all duration-700">

View Projects

</button>

<button class="border border-white/20
px-10 py-5 rounded-2xl text-white">

Hire Me

</button>

</div>

</div>

<div data-aos="zoom-in"
class="relative">

<img
class="rounded-[40px] shadow-2xl
hover:scale-105 transition-all duration-700"
src="https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?q=80&w=1200&auto=format&fit=crop"
/>

</div>

</div>

</section>

"""

def generate_skills_section(theme):

    return f"""

<section class="py-32 px-10 {theme['background']}">

<div class="max-w-7xl mx-auto">

<h2 class="text-6xl font-black text-center mb-20 {theme['heading']}">

Skills & Expertise

</h2>

<div class="grid md:grid-cols-3 gap-10">

<div class="{theme['card']} p-10 rounded-3xl">

<h3 class="text-3xl font-black mb-6 text-white">

Frontend

</h3>

<p class="{theme['text']}">

React, NextJS, TailwindCSS

</p>

</div>

<div class="{theme['card']} p-10 rounded-3xl">

<h3 class="text-3xl font-black mb-6 text-white">

Backend

</h3>

<p class="{theme['text']}">

Python, Flask, NodeJS

</p>

</div>

<div class="{theme['card']} p-10 rounded-3xl">

<h3 class="text-3xl font-black mb-6 text-white">

AI Tools

</h3>

<p class="{theme['text']}">

OpenAI, Groq, Automation

</p>

</div>

</div>

</div>

</section>

"""
# =========================================
# PREMIUM FOOTER
# =========================================

def generate_premium_footer(theme):

    return f"""

<footer class="py-20 px-10 border-t border-white/10 relative overflow-hidden">

    <div class="absolute w-[400px] h-[400px]
    bg-cyan-500/10 blur-3xl rounded-full top-[-150px] left-[-150px]"></div>

    <div class="absolute w-[400px] h-[400px]
    bg-purple-500/10 blur-3xl rounded-full bottom-[-150px] right-[-150px]"></div>

    <div class="max-w-7xl mx-auto relative z-10">

        <div class="grid md:grid-cols-3 gap-16">

            <div>

                <h2 class="text-4xl font-black mb-6 {theme['heading']}">

                    Powered By AI 🚀

                </h2>

                <p class="{theme['text']} text-lg leading-relaxed">

                    Premium AI generated websites with
                    modern UI, animations and dynamic layouts.

                </p>

            </div>

            <div>

                <h3 class="text-2xl font-bold mb-6 {theme['heading']}">

                    Quick Links

                </h3>

                <div class="flex flex-col gap-4 {theme['text']}">

                    <a href="#" class="hover:text-cyan-400 transition-all duration-500">

                        Home

                    </a>

                    <a href="#" class="hover:text-cyan-400 transition-all duration-500">

                        About

                    </a>

                    <a href="#" class="hover:text-cyan-400 transition-all duration-500">

                        Projects

                    </a>

                    <a href="#" class="hover:text-cyan-400 transition-all duration-500">

                        Contact

                    </a>

                </div>

            </div>

            <div>

                <h3 class="text-2xl font-bold mb-6 {theme['heading']}">

                    Connect

                </h3>

                <div class="flex gap-6 text-3xl">

                    <span class="hover:scale-125 transition-all duration-500 cursor-pointer">
                        🚀
                    </span>

                    <span class="hover:scale-125 transition-all duration-500 cursor-pointer">
                        ⚡
                    </span>

                    <span class="hover:scale-125 transition-all duration-500 cursor-pointer">
                        🔥
                    </span>

                </div>

            </div>

        </div>

        <div class="border-t border-white/10 mt-16 pt-8 text-center">

            <p class="{theme['text']}">

                © 2026 AI Website Generator • All Rights Reserved

            </p>

        </div>

    </div>

</footer>

"""