"""
MBTI Analyzer Module
Maps Big Five personality traits to MBTI personality types and provides comprehensive analysis.
"""


class MBTIAnalyzer:
    """Analyzes Big Five scores and maps them to MBTI personality types"""

    def __init__(self):
        """Initialize the MBTI analyzer with type mappings"""
        self.mbti_types = {
            'INTJ': {
                'name':
                'The Architect',
                'description':
                'Imaginative and strategic thinkers, with a plan for everything.',
                'strengths': [
                    'Strategic thinking', 'Independence', 'Determination',
                    'Long-term focus'
                ],
                'weaknesses': [
                    'Overly critical', 'Loathe highly structured environments',
                    'Clueless in romance'
                ],
                'careers': [
                    'Scientist', 'Engineer', 'Professor', 'Lawyer', 'Judge',
                    'Manager'
                ],
                'famous_people': [
                    'Elon Musk', 'Stephen Hawking', 'Isaac Newton',
                    'Nikola Tesla'
                ]
            },
            'INTP': {
                'name':
                'The Thinker',
                'description':
                'Innovative inventors with an unquenchable thirst for knowledge.',
                'strengths':
                ['Analytical', 'Original', 'Open-minded', 'Curious'],
                'weaknesses':
                ['Disconnected', 'Insensitive', 'Dissatisfied', 'Impatient'],
                'careers': [
                    'Scientist', 'Mathematician', 'Philosopher', 'Architect',
                    'Professor'
                ],
                'famous_people': [
                    'Albert Einstein', 'Charles Darwin', 'Socrates',
                    'Abraham Lincoln'
                ]
            },
            'ENTJ': {
                'name':
                'The Commander',
                'description':
                'Bold, imaginative and strong-willed leaders, always finding a way.',
                'strengths':
                ['Efficient', 'Energetic', 'Self-confident', 'Strong-willed'],
                'weaknesses': [
                    'Stubborn', 'Impatient', 'Arrogant',
                    'Poor handling of emotions'
                ],
                'careers':
                ['CEO', 'Manager', 'Entrepreneur', 'Judge', 'Lawyer'],
                'famous_people': [
                    'Steve Jobs', 'Margaret Thatcher', 'Franklin D. Roosevelt',
                    'Bill Gates'
                ]
            },
            'ENTP': {
                'name':
                'The Debater',
                'description':
                'Smart and curious thinkers who cannot resist an intellectual challenge.',
                'strengths': [
                    'Knowledgeable', 'Quick thinker', 'Original',
                    'Excellent brainstormer'
                ],
                'weaknesses': [
                    'Argumentative', 'Insensitive', 'Intolerant',
                    'Difficulty focusing'
                ],
                'careers': [
                    'Inventor', 'Lawyer', 'Psychologist', 'Systems analyst',
                    'Entrepreneur'
                ],
                'famous_people': [
                    'Walt Disney', 'Thomas Edison', 'Leonardo da Vinci',
                    'Mark Twain'
                ]
            },
            'INFJ': {
                'name':
                'The Advocate',
                'description':
                'Quiet and mystical, yet very inspiring and tireless idealists.',
                'strengths':
                ['Creative', 'Insightful', 'Inspiring', 'Decisive'],
                'weaknesses': [
                    'Sensitive', 'Extremely private', 'Perfectionist',
                    'Burns out easily'
                ],
                'careers':
                ['Counselor', 'Writer', 'Teacher', 'Artist', 'Psychologist'],
                'famous_people': [
                    'Martin Luther King Jr.', 'Nelson Mandela',
                    'Mother Teresa', 'Plato'
                ]
            },
            'INFP': {
                'name':
                'The Mediator',
                'description':
                'Poetic, kind and altruistic people, always eager to help a good cause.',
                'strengths': ['Idealistic', 'Loyal', 'Adaptable', 'Curious'],
                'weaknesses': [
                    'Too idealistic', 'Too altruistic', 'Impractical',
                    'Dislike dealing with data'
                ],
                'careers':
                ['Writer', 'Artist', 'Counselor', 'Teacher', 'Psychologist'],
                'famous_people': [
                    'William Shakespeare', 'J.R.R. Tolkien',
                    'Vincent van Gogh', 'John Lennon'
                ]
            },
            'ENFJ': {
                'name':
                'The Protagonist',
                'description':
                'Charismatic and inspiring leaders, able to mesmerize their listeners.',
                'strengths':
                ['Tolerant', 'Reliable', 'Charismatic', 'Altruistic'],
                'weaknesses': [
                    'Overly idealistic', 'Too selfless', 'Sensitive',
                    'Fluctuating self-esteem'
                ],
                'careers':
                ['Teacher', 'Counselor', 'Coach', 'Facilitator', 'Politician'],
                'famous_people': [
                    'Barack Obama', 'Oprah Winfrey', 'Maya Angelou',
                    'John F. Kennedy'
                ]
            },
            'ENFP': {
                'name':
                'The Campaigner',
                'description':
                'Enthusiastic, creative and sociable free spirits, who can always find a reason to smile.',
                'strengths': [
                    'Curious', 'Observant', 'Energetic',
                    'Excellent communicator'
                ],
                'weaknesses': [
                    'Poor practical skills', 'Difficulty focusing',
                    'Overthinks', 'Stressed easily'
                ],
                'careers': [
                    'Journalist', 'Actor', 'TV anchor', 'Entrepreneur',
                    'Counselor'
                ],
                'famous_people': [
                    'Robin Williams', 'Will Smith', 'Ellen DeGeneres',
                    'Walt Disney'
                ]
            },
            'ISTJ': {
                'name':
                'The Logistician',
                'description':
                'Practical and fact-minded, reliable and responsible.',
                'strengths': ['Honest', 'Direct', 'Strong-willed', 'Dutiful'],
                'weaknesses': [
                    'Stubborn', 'Insensitive', 'Judgmental',
                    'Unreasonably blame themselves'
                ],
                'careers':
                ['Accountant', 'Detective', 'Judge', 'Lawyer', 'Manager'],
                'famous_people': [
                    'George Washington', 'Warren Buffett', 'Natalie Portman',
                    'Denzel Washington'
                ]
            },
            'ISFJ': {
                'name':
                'The Protector',
                'description':
                'Warm-hearted and dedicated, always ready to protect their loved ones.',
                'strengths':
                ['Supportive', 'Reliable', 'Patient', 'Imaginative'],
                'weaknesses':
                ['Humble', 'Shy', 'Repress feelings', 'Overload themselves'],
                'careers': [
                    'Administrator', 'Manager', 'Psychologist', 'Artist',
                    'Teacher'
                ],
                'famous_people':
                ['Mother Teresa', 'Kate Middleton', 'Jimmy Carter', 'Beyoncé']
            },
            'ESTJ': {
                'name':
                'The Executive',
                'description':
                'Excellent administrators, unsurpassed at managing things or people.',
                'strengths': ['Dedicated', 'Strong-willed', 'Direct', 'Loyal'],
                'weaknesses': [
                    'Inflexible',
                    'Uncomfortable with unconventional situations',
                    'Judgmental'
                ],
                'careers':
                ['Judge', 'Lawyer', 'Executive', 'Administrator', 'Manager'],
                'famous_people': [
                    'Vince Lombardi', 'Frank Sinatra', 'John D. Rockefeller',
                    'Henry Ford'
                ]
            },
            'ESFJ': {
                'name':
                'The Consul',
                'description':
                'Extraordinarily caring, social and popular people, always eager to help.',
                'strengths':
                ['Strong practical skills', 'Loyal', 'Sensitive', 'Warm'],
                'weaknesses': [
                    'Worried about social status', 'Inflexible',
                    'Reluctant to innovate'
                ],
                'careers': [
                    'Administrator', 'Manager', 'Teacher', 'Social worker',
                    'Nurse'
                ],
                'famous_people': [
                    'Bill Clinton', 'Danny Glover', 'Nancy Kerrigan',
                    'Terry Bradshaw'
                ]
            },
            'ISTP': {
                'name':
                'The Virtuoso',
                'description':
                'Bold and practical experimenters, masters of all kinds of tools.',
                'strengths':
                ['Tolerant', 'Efficient', 'Flexible', 'Prioritize'],
                'weaknesses':
                ['Stubborn', 'Insensitive', 'Private', 'Easily bored'],
                'careers': [
                    'Mechanic', 'Engineer', 'Graphic designer', 'Carpenter',
                    'Pilot'
                ],
                'famous_people': [
                    'Clint Eastwood', 'Amelia Earhart', 'Kristen Stewart',
                    'Daniel Craig'
                ]
            },
            'ISFP': {
                'name':
                'The Adventurer',
                'description':
                'Flexible and charming artists, always ready to explore new possibilities.',
                'strengths':
                ['Charming', 'Sensitive', 'Imaginative', 'Passionate'],
                'weaknesses': [
                    'Fiercely independent', 'Unpredictable', 'Easily stressed',
                    'Overly competitive'
                ],
                'careers':
                ['Artist', 'Musician', 'Designer', 'Teacher', 'Psychologist'],
                'famous_people': [
                    'Marilyn Monroe', 'Michael Jackson', 'Britney Spears',
                    'Kevin Costner'
                ]
            },
            'ESTP': {
                'name':
                'The Entrepreneur',
                'description':
                'Smart, energetic and very perceptive people, truly enjoy living on the edge.',
                'strengths':
                ['Tolerant', 'Energetic', 'Creative', 'Perceptive'],
                'weaknesses':
                ['Insensitive', 'Impatient', 'Risk-prone', 'Unstructured'],
                'careers': [
                    'Sales representative', 'Marketing specialist', 'Actor',
                    'Police officer'
                ],
                'famous_people':
                ['Donald Trump', 'Madonna', 'Bruce Willis', 'Eddie Murphy']
            },
            'ESFP': {
                'name':
                'The Entertainer',
                'description':
                'Spontaneous, energetic and enthusiastic people – life is never boring around them.',
                'strengths': ['Bold', 'Original', 'Aesthetics', 'Showmanship'],
                'weaknesses': [
                    'Sensitive', 'Conflict-averse', 'Easily bored',
                    'Poor long-term planning'
                ],
                'careers':
                ['Artist', 'Designer', 'Counselor', 'Social worker', 'Coach'],
                'famous_people': [
                    'Marilyn Monroe', 'Will Smith', 'Justin Bieber',
                    'Katy Perry'
                ]
            }
        }

    def determine_mbti_type(self, big_five_scores):
        """
        Determine MBTI type based on Big Five personality scores
        
        Args:
            big_five_scores (dict): Dictionary of Big Five trait scores
            
        Returns:
            dict: MBTI type information including type, confidence, and detailed analysis
        """
        # Extract scores
        openness = big_five_scores.get('Openness', 50)
        conscientiousness = big_five_scores.get('Conscientiousness', 50)
        extraversion = big_five_scores.get('Extraversion', 50)
        agreeableness = big_five_scores.get('Agreeableness', 50)
        neuroticism = big_five_scores.get('Neuroticism', 50)

        # Determine MBTI dimensions
        # E/I - Extraversion vs Introversion
        e_i = 'E' if extraversion >= 50 else 'I'
        e_i_confidence = abs(extraversion - 50) / 50

        # S/N - Sensing vs Intuition (based on Openness)
        s_n = 'N' if openness >= 50 else 'S'
        s_n_confidence = abs(openness - 50) / 50

        # T/F - Thinking vs Feeling (based on Agreeableness, inverted)
        t_f = 'F' if agreeableness >= 50 else 'T'
        t_f_confidence = abs(agreeableness - 50) / 50

        # J/P - Judging vs Perceiving (based on Conscientiousness)
        j_p = 'J' if conscientiousness >= 50 else 'P'
        j_p_confidence = abs(conscientiousness - 50) / 50

        # Construct MBTI type
        mbti_type = e_i + s_n + t_f + j_p

        # Calculate overall confidence
        overall_confidence = (e_i_confidence + s_n_confidence +
                              t_f_confidence + j_p_confidence) / 4

        # Get type information
        type_info = self.mbti_types.get(
            mbti_type, {
                'name': 'Unknown Type',
                'description': 'Type information not available',
                'strengths': [],
                'weaknesses': [],
                'careers': [],
                'famous_people': []
            })

        return {
            'type': mbti_type,
            'name': type_info['name'],
            'description': type_info['description'],
            'strengths': type_info['strengths'],
            'weaknesses': type_info['weaknesses'],
            'careers': type_info['careers'],
            'famous_people': type_info['famous_people'],
            'confidence': round(overall_confidence * 100, 1),
            'dimension_breakdown': {
                'E/I': {
                    'preference': e_i,
                    'confidence': round(e_i_confidence * 100, 1)
                },
                'S/N': {
                    'preference': s_n,
                    'confidence': round(s_n_confidence * 100, 1)
                },
                'T/F': {
                    'preference': t_f,
                    'confidence': round(t_f_confidence * 100, 1)
                },
                'J/P': {
                    'preference': j_p,
                    'confidence': round(j_p_confidence * 100, 1)
                }
            }
        }

    def generate_development_suggestions(self, mbti_info, big_five_scores):
        """Generate personalized development suggestions based on MBTI type and Big Five scores"""
        suggestions = []
        mbti_type = mbti_info['type']

        # General MBTI-based suggestions
        if mbti_type.startswith('I'):
            suggestions.append({
                'category': 'Social Development',
                'suggestion':
                'Practice expressing your ideas in small group settings to build confidence in sharing your insights.',
                'priority': 'Medium'
            })

        if mbti_type.startswith('E'):
            suggestions.append({
                'category': 'Self-Reflection',
                'suggestion':
                'Schedule regular quiet time for reflection and deep thinking to balance your social energy.',
                'priority': 'Medium'
            })

        if 'N' in mbti_type:
            suggestions.append({
                'category': 'Practical Skills',
                'suggestion':
                'Focus on developing attention to detail and practical implementation skills.',
                'priority': 'Medium'
            })

        if 'S' in mbti_type:
            suggestions.append({
                'category': 'Innovation',
                'suggestion':
                'Explore new perspectives and creative approaches to familiar problems.',
                'priority': 'Medium'
            })

        if 'T' in mbti_type:
            suggestions.append({
                'category': 'Emotional Intelligence',
                'suggestion':
                'Practice considering the emotional impact of decisions and developing empathy.',
                'priority': 'High'
            })

        if 'F' in mbti_type:
            suggestions.append({
                'category': 'Analytical Thinking',
                'suggestion':
                'Develop logical analysis skills and practice objective decision-making.',
                'priority': 'Medium'
            })

        if 'J' in mbti_type:
            suggestions.append({
                'category': 'Flexibility',
                'suggestion':
                'Practice being more adaptable and open to changing plans when needed.',
                'priority': 'Medium'
            })

        if 'P' in mbti_type:
            suggestions.append({
                'category': 'Organization',
                'suggestion':
                'Develop planning and organizational systems that work with your flexible nature.',
                'priority': 'High'
            })

        # Add Big Five specific suggestions
        if big_five_scores.get('Neuroticism', 50) > 60:
            suggestions.append({
                'category': 'Stress Management',
                'suggestion':
                'Develop stress management techniques like mindfulness, exercise, or professional support.',
                'priority': 'High'
            })

        if big_five_scores.get('Openness', 50) < 40:
            suggestions.append({
                'category': 'Growth Mindset',
                'suggestion':
                'Challenge yourself to try one new experience or learn about one new topic each month.',
                'priority': 'Medium'
            })

        return suggestions

    def get_compatibility_insights(self, mbti_type):
        """Get relationship and work compatibility insights"""
        compatibility = {
            'romantic_matches': [],
            'friendship_matches': [],
            'work_partnerships': [],
            'potential_conflicts': []
        }

        # Simplified compatibility rules
        type_first_letter = mbti_type[0]
        type_last_letter = mbti_type[-1]

        if type_first_letter == 'E':
            compatibility['romantic_matches'].append(
                'Introverted types for balance')
            compatibility['friendship_matches'].append(
                'Other extraverts for energy')
        else:
            compatibility['romantic_matches'].append(
                'Extraverted types for balance')
            compatibility['friendship_matches'].append(
                'Other introverts for understanding')

        if type_last_letter == 'J':
            compatibility['work_partnerships'].append(
                'Perceiving types for flexibility')
            compatibility['potential_conflicts'].append(
                'May clash with very spontaneous people')
        else:
            compatibility['work_partnerships'].append(
                'Judging types for structure')
            compatibility['potential_conflicts'].append(
                'May clash with very rigid people')

        return compatibility
