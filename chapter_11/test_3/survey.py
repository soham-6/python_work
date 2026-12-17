"""A module to contain an anonymous survey class."""

class AnonymousSurvey:
    """A simple attempt to model a survey."""
    def __init__(self, question):
        """Store a question and prepare to store it's responses."""
        self.question = question
        self.responses = []

    def show_question(self):
        """Display the survey question."""
        print(self.question)

    def store_responses(self, new_response):
        """Store the responses by the users."""
        self.responses.append(new_response)

    def show_results(self):
        """Display the survey results."""
        print("The survey results are as follows:")
        for response in self.responses:
            print(f"- {response}")