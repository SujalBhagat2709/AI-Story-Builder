from story_engine import StoryEngine


class StoryApp:

    def __init__(self):

        self.engine = StoryEngine()

    def show_menu(self):

        print("\n==============================")

        print("      AI STORY BUILDER")

        print("==============================")

        print("1. Fantasy")

        print("2. Horror")

        print("3. Sci-Fi")

        print("4. Mystery")

        print("5. Adventure")

    def start(self):

        self.show_menu()

        choice = input("\nChoose Genre: ")

        genre = self.engine.get_genre(choice)

        if genre is None:

            print("\nInvalid Genre")

            return

        print("\nEnter Story Details\n")

        character = input("Main Character: ")

        location = input("Location: ")

        mission = input("Mission: ")

        print("\nGenerating Story...\n")

        story = self.engine.generate_story(

            genre,

            character,

            location,

            mission

        )

        print("=" * 50)

        print(story)

        print("=" * 50)

        file_name = self.engine.save_story(

            story

        )

        print(f"\nStory Saved As: {file_name}")


if __name__ == "__main__":

    app = StoryApp()

    app.start()