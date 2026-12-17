from survey import AnonymousSurvey

def test_store_single_response():
    """Test that a single reponse is stored properly."""
    question = "What is your favorite language? "
    language_survey = AnonymousSurvey(question)
    language_survey.store_responses("Python")
    assert "Python" in language_survey.responses

def test_store_three_responses():
    """Test that a single reponse is stored properly."""
    question = "What is your favorite language? "
    language_survey = AnonymousSurvey(question)
    reponses = ["Python", "C", "Java"]
    for response in reponses:
        language_survey.store_responses(response)
    for response in reponses:
        assert response in language_survey.responses