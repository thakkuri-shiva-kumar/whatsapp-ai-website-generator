def get_theme(website_type):

    themes = {

        # =========================================
        # PORTFOLIO
        # =========================================

        "portfolio": {

            "background":
            "bg-gradient-to-br from-[#0f172a] via-[#1e293b] to-[#312e81]",

            "primary":
            "from-cyan-400 to-blue-500",

            "card":
            "bg-white/10 backdrop-blur-xl border border-white/20 shadow-2xl",

            "button":
            "bg-gradient-to-r from-cyan-400 to-blue-500",

            "heading":
            "text-white",

            "text":
            "text-gray-300",

            "hover":
            "hover:scale-105 hover:-translate-y-2 transition-all duration-700"

        },

        # =========================================
        # MODERN
        # =========================================

        "modern": {

            "background":
            "bg-gradient-to-br from-slate-100 via-white to-slate-200",

            "primary":
            "from-blue-500 to-indigo-500",

            "card":
            "bg-white/80 backdrop-blur-xl border border-slate-200 shadow-2xl",

            "button":
            "bg-gradient-to-r from-blue-500 to-indigo-500",

            "heading":
            "text-gray-900",

            "text":
            "text-gray-700",

            "hover":
            "hover:scale-105 hover:-translate-y-2 transition-all duration-500"

        },

        # =========================================
        # STARTUP
        # =========================================

        "startup": {

            "background":
            "bg-gradient-to-br from-cyan-50 via-white to-purple-100",

            "primary":
            "from-cyan-500 to-purple-500",

            "card":
            "bg-white/60 backdrop-blur-xl border border-white/30 shadow-2xl",

            "button":
            "bg-gradient-to-r from-cyan-500 to-purple-500",

            "heading":
            "text-gray-900",

            "text":
            "text-gray-600",

            "hover":
            "hover:scale-105 hover:-translate-y-2 transition-all duration-500"

        },

        # =========================================
        # GYM
        # =========================================

        "gym": {

            "background":
            "bg-black",

            "primary":
            "from-red-500 to-orange-500",

            "card":
            "bg-zinc-900 border border-red-500/20 shadow-red-500/20 shadow-2xl",

            "button":
            "bg-red-500",

            "heading":
            "text-white",

            "text":
            "text-gray-400",

            "hover":
            "hover:scale-110 transition-all duration-500"

        },

        # =========================================
        # RESTAURANT
        # =========================================

        "restaurant": {

            "background":
            "bg-gradient-to-b from-amber-50 to-orange-100",

            "primary":
            "from-yellow-700 to-orange-500",

            "card":
            "bg-white shadow-2xl",

            "button":
            "bg-yellow-700",

            "heading":
            "text-gray-900",

            "text":
            "text-gray-700",

            "hover":
            "hover:scale-105 transition-all duration-500"

        },

        # =========================================
        # FUTURISTIC
        # =========================================

        "futuristic": {

            "background":
            "bg-gradient-to-br from-[#0f172a] via-[#1e1b4b] to-[#312e81]",

            "primary":
            "from-cyan-400 to-purple-500",

            "card":
            "bg-white/10 backdrop-blur-xl border border-white/20",

            "button":
            "bg-cyan-400 hover:bg-cyan-300",

            "heading":
            "text-white",

            "text":
            "text-white",

            "hover":
            "hover:scale-105 transition-all duration-500"

        },

        # =========================================
        # LUXURY
        # =========================================

        "luxury": {

            "background":
            "bg-gradient-to-br from-[#1c1917] via-[#292524] to-[#44403c]",

            "primary":
            "from-yellow-500 to-orange-500",

            "card":
            "bg-[#2c241d]/80 backdrop-blur-xl border border-amber-400/20",

            "button":
            "bg-amber-400 hover:bg-amber-300",

            "heading":
            "text-white",

            "text":
            "text-white",

            "hover":
            "hover:scale-105 transition-all duration-500"

        }

    }

    selected_theme = themes.get(
        website_type,
        themes["startup"]
    )

    # =========================================
    # SAFE DEFAULTS
    # =========================================

    selected_theme.setdefault(
        "heading",
        "text-white"
    )

    selected_theme.setdefault(
        "text",
        "text-gray-300"
    )

    selected_theme.setdefault(
        "button",
        "bg-blue-500"
    )

    selected_theme.setdefault(
        "card",
        "bg-white"
    )

    selected_theme.setdefault(
        "hover",
        "hover:scale-105 transition-all duration-500"
    )

    return selected_theme