import flet as ft

# =====================================
# COLORS
# =====================================

BACKGROUND = "#0F172A"
CARD = "#1E293B"
ACCENT = "#06B6D4"
TEXT = "white"
SUBTEXT = "#CBD5E1"


# =====================================
# REUSABLE COMPONENTS
# =====================================

def card(content):
    return ft.Container(
        content=content,
        bgcolor=CARD,
        padding=20,
        border_radius=15,
        margin=10,
    )


def heading(text):
    return ft.Text(
        text,
        size=28,
        weight=ft.FontWeight.BOLD,
        color=ACCENT,
    )


def skill_chip(text):
    return ft.Container(
        content=ft.Text(
            text,
            color="white",
            weight=ft.FontWeight.BOLD,
        ),
        bgcolor=ACCENT,
        padding=10,
        border_radius=60,
    )


def timeline_item(title, description):
    return ft.Row(
        [
            ft.Icon(
                ft.Icons.CHECK_CIRCLE,
                color=ACCENT,
            ),
            ft.Column(
                [
                    ft.Text(
                        title,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT,
                    ),
                    ft.Text(
                        description,
                        color=SUBTEXT,
                    ),
                ],
                spacing=2,
            ),
        ],
        spacing=15,
    )


def certificate_card(image, title):
    return ft.Container(
        width=220,
        bgcolor="#334155",
        border_radius=15,
        padding=10,
        margin=5,
        content=ft.Column(
            [
                ft.Image(
                    src=image,
                    width=200,
                    height=140,
                ),

                ft.Text(
                    title,
                    text_align=ft.TextAlign.CENTER,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT,
                    size=14,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
    )


def main(page: ft.Page):

    page.title = "Engineering Portfolio"

    page.theme_mode = ft.ThemeMode.DARK

    page.bgcolor = BACKGROUND

    page.scroll = ft.ScrollMode.AUTO

    page.padding = 20

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        # =====================================
    # HERO SECTION
    # =====================================

    hero = card(

        ft.Row(

            [

                ft.CircleAvatar(
                    foreground_image_src="profile.jpeg",
                    radius=75,
                ),

                ft.Column(

                    [

                        ft.Text(
                            "KANDJABANGA PAULUS TANGENI-OMWENE",
                            size=32,
                            weight=ft.FontWeight.BOLD,
                            color=TEXT,
                        ),

                        ft.Text(
                            "Electrical Engineering Student",
                            size=20,
                            color=SUBTEXT,
                        ),

                        ft.Text(
                            "University of Namibia",
                            size=18,
                            color=SUBTEXT,
                        ),

                        ft.Text(
                            "Third Year",
                            size=16,
                            color=SUBTEXT,
                        ),

                    ],

                    spacing=8,
                    expand=True,

                ),

            ],

            vertical_alignment=ft.CrossAxisAlignment.CENTER,

        )

    )

    # =====================================
    # ABOUT ME
    # =====================================

    about = card(

        ft.Column(

            [

                heading("About Me"),

                ft.Text(

                    "I am an Electrical Engineering student at the University "
                    "of Namibia with a passion for software development, "
                    "Python programming, MATLAB, engineering design and "
                    "problem solving. I enjoy developing practical software "
                    "solutions that improve engineering processes.",

                    color=SUBTEXT,

                    size=16,

                ),

            ]

        )

    )

    # =====================================
    # PERSONAL INFORMATION
    # =====================================

    personal = card(

        ft.Column(

            [

                heading("Personal Information"),

                ft.Row(
                    [
                        ft.Icon(ft.Icons.PERSON, color=ACCENT),
                        ft.Text(
                            "Name: Kandjabanga Paulus Tangeni-Omwene",
                            color=TEXT,
                        ),
                    ]
                ),

                ft.Row(
                    [
                        ft.Icon(ft.Icons.SCHOOL, color=ACCENT),
                        ft.Text(
                            "Institution: University of Namibia",
                            color=TEXT,
                        ),
                    ]
                ),

                ft.Row(
                    [
                        ft.Icon(ft.Icons.BOOK, color=ACCENT),
                        ft.Text(
                            "Programme: Electrical Engineering",
                            color=TEXT,
                        ),
                    ]
                ),

            ],

        )

    )

    # =====================================
    # ENGINEERING SKILLS
    # =====================================

    skills = card(

        ft.Column(

            [

                heading("Engineering Skills"),

                ft.Text(
                    "Programming languages, engineering software and technical skills.",
                    color=SUBTEXT,
                ),

                ft.Row(

                    [

                        skill_chip("Python"),
                        skill_chip("MATLAB"),
                        skill_chip("Flet"),
                        skill_chip("Simulink"),

                    ],

                    wrap=True,

                ),

                ft.Row(

                    [

                        skill_chip("C++"),
                        skill_chip("Power Systems"),
                        skill_chip("Engineering Mathematics"),
                        skill_chip("Problem Solving"),

                    ],

                    wrap=True,

                ),

            ],

            spacing=15,

        )

    )

    # =====================================
    # PROJECT TIMELINE
    # =====================================

    timeline = card(

        ft.Column(

            [

                heading("Project Timeline"),

                timeline_item(
                    "Week 1",
                    "Researched project requirements and planned the portfolio.",
                ),

                timeline_item(
                    "Week 2",
                    "Completed MATLAB online training and certifications.",
                ),

                timeline_item(
                    "Week 3",
                    "Developed the portfolio interface using Python and Flet.",
                ),

                timeline_item(
                    "Week 4",
                    "Uploaded the project to GitHub and documented the work.",
                ),

                timeline_item(
                    "Week 5",
                    "Tested, debugged and finalized the engineering portfolio.",
                ),

            ],

            spacing=15,

        )

    )

    # =====================================
    # MATLAB ACHIEVEMENT HUB
    # =====================================

    matlab = card(

        ft.Column(

            [

                heading("MATLAB Achievement Hub"),

                ft.Text(
                    "The following certificates demonstrate my MATLAB learning journey.",
                    color=SUBTEXT,
                ),

                ft.Row(

                    [

                        certificate_card(
                            "certificates/matlab_onramp.jpg",
                            "MATLAB Onramp",
                        ),

                        certificate_card(
                            "certificates/machine_learning_onramp.jpg",
                            "Machine Learning Onramp",
                        ),

                        certificate_card(
                            "certificates/simulink_onramp.jpg",
                            "Simulink Onramp",
                        ),

                        certificate_card(
                            "certificates/explore_data_with_matlab_plots.jpg",
                            "Explore Data with MATLAB",
                        ),

                    ],

                    wrap=True,

                ),

                ft.Row(

                    [

                        certificate_card(
                            "certificates/matlab_desktop_tools.jpg",
                            "Desktop Tools",
                        ),

                        certificate_card(
                            "certificates/calculations_with_vectors_and_matrices.jpg",
                            "Calculations with Vectors and Matrices",
                        ),

                        certificate_card(
                            "certificates/make_and_manipulate_matrices.jpg",
                            "Make and Manipulate matrices",
                        ),

                        certificate_card(
                            "certificates/matlab_desktop.jpg",
                            "MATLAB Desktop",
                        ),

                    ],

                    wrap=True,

                ),

            ],

            spacing=15,

        )

    )

    # =====================================
    # GITHUB
    # =====================================

    github = github_card()

    # =====================================
    # PROJECT CONTRIBUTION
    # =====================================

    # use the global contribution card defined below

    # =====================================
    # CONTACT
    # =====================================

    contact = card(

        ft.Column(

            [

                heading("Contact Information"),

                ft.Row(

                    [

                        ft.Icon(
                            ft.Icons.EMAIL,
                            color=ACCENT,
                        ),

                        ft.Text(
                            "Email: kpaulus200@gmail.com",
                            color=TEXT,
                        ),

                    ]

                ),

                ft.Row(

                    [

                        ft.Icon(
                            ft.Icons.LINK,
                            color=ACCENT,
                        ),

                        ft.Text(
                            "GitHub: github.com/Humble-desighner",
                            color=TEXT,
                        ),

                    ]

                ),

                ft.Row(

                    [

                        ft.Icon(
                            ft.Icons.PHONE,
                            color=ACCENT,
                        ),

                        ft.Text(
                            "Phone: +264 81 322 5560",
                            color=TEXT,
                        ),

                    ]

                ),

            ],

            spacing=15,

        )

    )

    footer = ft.Container(

        padding=20,

        content=ft.Text(

            "© 2025 Kandjabanga Paulus Tangeni-Omwene | Engineering Portfolio",

            color=SUBTEXT,

            text_align=ft.TextAlign.CENTER,

        ),

    )

    page.add(

        hero,

        about,

        personal,

        skills,

        timeline,

        matlab,

        github,

        contribution,

        contact,

        footer,

    )

def github_card():

    return card(

        ft.Column(

            [

                heading("GitHub Repository"),

                ft.Text(
                    "Screenshot of my GitHub repository containing my portfolio project.",
                    color=SUBTEXT,
                ),

                ft.Image(
                    src="github evidence.jpeg",
                    width=700,
                    height=350,
                ),

            ],

            spacing=15,

        )

    )


contribution = card(

    ft.Column(

        [

            heading("Project Contribution"),

            ft.Text(
                "Click the button below to watch my project contribution video.",
                color=SUBTEXT,
            ),

            ft.Icon(
                ft.Icons.VIDEO_CAMERA_BACK,
                size=80,
                color=ACCENT,
            ),

            ft.ElevatedButton(

                "Watch Contribution Video",

                icon=ft.Icons.PLAY_ARROW,

                url="https://drive.google.com/file/d/1z9FJrlXNzb4qNR4x0cesKLsUe5UGz0Xe/view?usp=drive_link",

            ),

        ],

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,

    )

)


ft.app(
    target=main,
    assets_dir="assets",
)