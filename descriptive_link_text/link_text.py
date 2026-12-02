# =========================================================
# DEMO CODE NOTICE:
# This code is for demonstration purposes only.
# It is not intended for production use and may include:
#   - Intentional accessibility violations
#   - Incomplete validation
#   - Unoptimised logic or structure
#   - Weak attempts to be "funny"
# We know you know this already, but y'know, just in case.
# =========================================================
import sys
sys.path.append('..')
from shared.components import create_header, create_footer

import random
import string

from fasthtml.common import *
from fasthtml.pico import picolink

app = FastHTML(hdrs=(picolink,
                     Link(rel="stylesheet", href="site.css"),
                     Link(rel="stylesheet", href="link_text.css")), 
                     htmlkw={'lang':'en'}, 
                     title='Descriptive Link Text')

def create_article(h_text, p_text, l_text):
    url = ''.join(random.choice(string.ascii_letters + string.digits) for i in range(12))
    return Article(
        H3(h_text),
        P(p_text, " ", A(l_text, href=f"https://dk-dispatch.dkd/article-{url}")),
    )

def blog_articles():
    posts = [
        (
            "This week's hustling hero: QuantumYield™ financier Trent Velocity",
            "Find out why those CERN eggheads consider him 'mathematically concerning'.",
            "Read more..."
        ),
        (
            "Should you accept a LinkedIn invite from your robovacuum?",
            "Advice from our Applied Appliances Psychologist on managing those tricky digital boundaries.",
            "Read more..."
        ),
        (
            "Top 5 Budget Clones for Freelancers",
            "Outsource your burnout to your face twin.",
            "View details..."
        ),
        (
            "Sovereign debt restructuring - who gets to rewrite the rules of recovery?",
            "Smart money says it should be Scooby-Doo.",
            "Read more..."
        ),
        (
            "Worried your smart home appliances are going to unionise?",
            "The top 5 signs a strike is looming. Number 3 will shock you!",
            "Learn more..."
        ),
        (
            "Mind Finance vs DozeCoin vs ThinkBank - make sleep work for you!",
            "Our experts find the best crypto deals for your REM cycles.",
            "Read more..."
        ),
        (
            Em("Sponsored: The Dark Side of Light-Based Nutrients"),
            "Can your food give you a tan AND anxiety?",
            "Read more..."
        ),
        (
            "Confessions of a Sentient Toaster",
            "An engaging tale of crumbs and consciousness.",
            "Read more..."
        ),
        (
            "DIY RoboChop Repairs",
            "Fix the most common autonomous lawnmower snags without violating IP law.",
            "Learn more..."
        ),
        (
            "Getting ghosted on your groceries?",
            "How to manage your smart fridge's mood swings.",
            "Read more..."
        ),
        (
            "Always in a rush? Struggling to hit your macros?",
            "Check out these 5 handy mechanically reclaimed meat snack recipes.",
            "Learn more..."
        )
    ]

    return [
        create_article(h_text, p_text, l_text)
        for h_text, p_text, l_text in posts
    ]

def create_main():
    return Main(
            H1('Welcome To The Dunning-Kruger Dispatch!'), 
            P("Our team of semi-certified contributors and algorithms work around the clock to bring you the stories that almost matter."),
            P("So please, dive in, read recklessly, share compulsively!", Em(" Truth is relative. Engagement is inevitable.")),
            H2('Latest Articles', id='latest-articles-heading'),
            Div(*blog_articles(), cls="articles"),
            cls='container',
            id='main-content'
        )

@app.get("/")
def home():
    return Body(
        create_header(), 
        create_main(), 
        create_footer()
    )

@app.get("/{fname:path}.{ext:static}")
def static(fname:str, ext:str): return FileResponse(f'{fname}.{ext}')

serve()