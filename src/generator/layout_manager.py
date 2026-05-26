import random


def select_hero_layout(hero_style):

    hero_layouts = {

        "dashboard-preview": [
            "startup_hero_v1",
            "startup_hero_v2"
        ],

        "minimal-center": [
            "minimal_hero_v1",
            "minimal_hero_v2"
        ],

        "video-background": [
            "gym_hero_v1",
            "gym_hero_v2"
        ],

        "chef-showcase": [
            "restaurant_hero_v1",
            "restaurant_hero_v2"
        ]

    }

    layouts = hero_layouts.get(

        hero_style,

        ["startup_hero_v1"]

    )

    return random.choice(layouts)

def select_navbar(navbar_style):

    navbars = {

        "glassmorphism": [
            "glass_navbar_v1",
            "glass_navbar_v2"
        ],

        "minimal": [
            "minimal_navbar_v1"
        ],

        "floating": [
            "floating_navbar_v1"
        ]

    }

    styles = navbars.get(

        navbar_style,

        ["glass_navbar_v1"]

    )

    return random.choice(styles)