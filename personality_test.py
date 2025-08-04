"""
Personality Test Module
Contains the PersonalityTest class that manages the Big Five personality assessment.
"""

from questions import PERSONALITY_QUESTIONS

class PersonalityTest:
    """Main personality test class implementing Big Five traits assessment"""
    
    def __init__(self):
        """Initialize the personality test with questions"""
        self.questions = PERSONALITY_QUESTIONS
        self.traits = {
            'Openness': 'openness',
            'Conscientiousness': 'conscientiousness', 
            'Extraversion': 'extraversion',
            'Agreeableness': 'agreeableness',
            'Neuroticism': 'neuroticism'
        }
    
    def get_total_questions(self):
        """Return total number of questions"""
        return len(self.questions)
    
    def get_question(self, question_number):
        """Get a specific question by number (1-indexed)"""
        if 1 <= question_number <= len(self.questions):
            return self.questions[question_number - 1]
        return None
    
    def validate_responses(self, responses):
        """Validate that all questions have been answered"""
        total_questions = len(self.questions)
        
        if len(responses) != total_questions:
            return False, f"Expected {total_questions} responses, got {len(responses)}"
        
        # Check that all responses are in valid range (1-5)
        for question_num, response in responses.items():
            if not isinstance(response, int) or response < 1 or response > 5:
                return False, f"Invalid response for question {question_num}: {response}"
        
        return True, "All responses valid"
    
    def get_questions_by_trait(self, trait):
        """Get all questions that measure a specific trait"""
        trait_questions = []
        for i, question in enumerate(self.questions):
            if question['trait'] == trait:
                trait_questions.append({
                    'question_number': i + 1,
                    'question': question['question'],
                    'reverse_scored': question['reverse_scored']
                })
        return trait_questions
    
    def get_trait_info(self):
        """Get information about all personality traits"""
        trait_info = {
            'Openness': {
                'description': 'Reflects your openness to new experiences, creativity, and intellectual curiosity',
                'high_description': 'Creative, curious, open-minded, and appreciative of art and beauty',
                'low_description': 'Practical, conventional, and prefers routine and familiar experiences'
            },
            'Conscientiousness': {
                'description': 'Measures your level of organization, responsibility, and self-discipline',
                'high_description': 'Organized, responsible, reliable, and goal-oriented',
                'low_description': 'Spontaneous, flexible, and prefers to keep options open'
            },
            'Extraversion': {
                'description': 'Indicates your tendency toward social interaction and external stimulation',
                'high_description': 'Outgoing, energetic, social, and assertive',
                'low_description': 'Reserved, quiet, and prefers solitary activities'
            },
            'Agreeableness': {
                'description': 'Reflects your cooperation, trust, and consideration for others',
                'high_description': 'Cooperative, trusting, helpful, and compassionate',
                'low_description': 'Competitive, skeptical, and values personal interests'
            },
            'Neuroticism': {
                'description': 'Measures emotional stability and stress management',
                'high_description': 'Tends to experience anxiety, mood swings, and emotional instability',
                'low_description': 'Emotionally stable, calm, and resilient under stress'
            }
        }
        return trait_info
