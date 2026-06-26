import random


class StoryEngine:

    def __init__(self):

        self.genres = {

            "1": "Fantasy",
            "2": "Horror",
            "3": "Sci-Fi",
            "4": "Mystery",
            "5": "Adventure"

        }

        self.events = {

            "Fantasy": [

                "A wise wizard appeared with an ancient spellbook.",

                "A dragon blocked the mountain path.",

                "A magical sword emerged from a stone.",

                "A hidden elf village welcomed the traveler.",

                "A cursed castle appeared in the fog."

            ],

            "Horror": [

                "The lights suddenly went out.",

                "Someone whispered your name from the darkness.",

                "A haunted mirror showed another face.",

                "Footsteps echoed behind you.",

                "An abandoned house slowly opened its door."

            ],

            "Sci-Fi": [

                "A spaceship landed nearby.",

                "An AI robot requested your help.",

                "A portal opened to another galaxy.",

                "Time suddenly stopped.",

                "A mysterious alien signal was detected."

            ],

            "Mystery": [

                "A secret letter arrived unexpectedly.",

                "A detective found a hidden clue.",

                "An old diary revealed an unknown name.",

                "A locked room contained strange evidence.",

                "Someone disappeared without leaving a trace."

            ],

            "Adventure": [

                "An old treasure map was discovered.",

                "A dangerous river blocked the journey.",

                "A mysterious cave appeared.",

                "A wild animal became an unexpected friend.",

                "A forgotten temple was uncovered."

            ]

        }

        self.endings = [

            "The mission was completed successfully.",

            "The hero became a legend.",

            "Peace returned to the kingdom.",

            "The mystery remained unsolved forever.",

            "A new adventure had just begun."

        ]

    def get_genre(self, choice):

        return self.genres.get(choice)

    def generate_story(

        self,

        genre,

        character,

        location,

        mission

    ):

        story = []

        story.append(

            f"Genre: {genre}\n"

        )

        story.append(

            f"{character} arrived at {location}."

        )

        story.append(

            f"The mission was to {mission}."

        )

        story.append("")

        used = random.sample(

            self.events[genre],

            3

        )

        for event in used:

            story.append(event)

        story.append("")

        story.append(

            random.choice(

                self.endings

            )

        )

        return "\n".join(story)

    def save_story(

        self,

        story

    ):

        with open(

            "story.txt",

            "w",

            encoding="utf-8"

        ) as file:

            file.write(story)

        return "story.txt"