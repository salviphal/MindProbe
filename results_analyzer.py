"""
Results Analyzer Module
Handles calculation of personality scores and generation of detailed results.
"""

import numpy as np
from questions import TRAIT_DESCRIPTIONS

class ResultsAnalyzer:
    """Analyzes personality test responses and generates comprehensive results"""
    
    def __init__(self):
        """Initialize the results analyzer"""
        self.trait_questions = {
            'openness': [1, 2, 3, 4, 5, 6],
            'conscientiousness': [7, 8, 9, 10, 11, 12],
            'extraversion': [13, 14, 15, 16, 17, 18],
            'agreeableness': [19, 20, 21, 22, 23, 24],
            'neuroticism': [25, 26, 27, 28, 29, 30]
        }
        
        # Questions that need reverse scoring (1-indexed)
        self.reverse_scored_questions = [4, 6, 8, 10, 12, 14, 17, 19, 21, 24, 27, 29]
    
    def calculate_scores(self, responses):
        """
        Calculate Big Five personality scores from user responses
        
        Args:
            responses (dict): Dictionary of question_number: response (1-5)
            
        Returns:
            dict: Complete results including scores and descriptions
        """
        # Convert responses to proper scoring
        scored_responses = self._apply_reverse_scoring(responses)
        
        # Calculate trait scores
        trait_scores = {}
        for trait, questions in self.trait_questions.items():
            raw_score = sum(scored_responses[q] for q in questions)
            # Convert to 0-100 scale (6 questions * 5 points = 30 max, 6 questions * 1 point = 6 min)
            normalized_score = ((raw_score - 6) / (30 - 6)) * 100
            trait_scores[trait.title()] = round(normalized_score, 1)
        
        # Generate descriptions
        descriptions = self._generate_descriptions(trait_scores)
        
        # Calculate additional metrics
        results = {
            'scores': trait_scores,
            'descriptions': descriptions,
            'raw_responses': responses,
            'scored_responses': scored_responses,
            'overall_profile': self._generate_overall_profile(trait_scores)
        }
        
        return results
    
    def _apply_reverse_scoring(self, responses):
        """Apply reverse scoring to appropriate questions"""
        scored_responses = {}
        
        for question_num, response in responses.items():
            if question_num in self.reverse_scored_questions:
                # Reverse score: 1->5, 2->4, 3->3, 4->2, 5->1
                scored_responses[question_num] = 6 - response
            else:
                scored_responses[question_num] = response
                
        return scored_responses
    
    def _generate_descriptions(self, trait_scores):
        """Generate detailed descriptions for each trait based on scores"""
        descriptions = {}
        
        for trait, score in trait_scores.items():
            trait_key = trait.lower()
            
            if trait_key in TRAIT_DESCRIPTIONS:
                trait_info = TRAIT_DESCRIPTIONS[trait_key]
                
                if score >= 70:
                    descriptions[trait] = trait_info['high']
                elif score >= 30:
                    descriptions[trait] = trait_info['moderate']
                else:
                    descriptions[trait] = trait_info['low']
            else:
                descriptions[trait] = f"Score: {score}/100 for {trait}"
                
        return descriptions
    
    def _generate_overall_profile(self, trait_scores):
        """Generate an overall personality profile summary"""
        # Find dominant traits (scores > 70)
        high_traits = [trait for trait, score in trait_scores.items() if score >= 70]
        
        # Find low traits (scores < 30)
        low_traits = [trait for trait, score in trait_scores.items() if score < 30]
        
        profile = {
            'dominant_traits': high_traits,
            'low_traits': low_traits,
            'average_score': round(np.mean(list(trait_scores.values())), 1),
            'score_range': round(max(trait_scores.values()) - min(trait_scores.values()), 1),
            'profile_type': self._determine_profile_type(trait_scores)
        }
        
        return profile
    
    def _determine_profile_type(self, trait_scores):
        """Determine overall personality profile type"""
        scores = trait_scores
        
        # High extraversion + high agreeableness
        if scores['Extraversion'] >= 60 and scores['Agreeableness'] >= 60:
            if scores['Conscientiousness'] >= 60:
                return "The Achiever - Outgoing, cooperative, and organized"
            else:
                return "The Socializer - Outgoing, friendly, and people-focused"
        
        # High conscientiousness + low neuroticism
        elif scores['Conscientiousness'] >= 70 and scores['Neuroticism'] <= 40:
            return "The Organizer - Reliable, stable, and methodical"
        
        # High openness + high extraversion
        elif scores['Openness'] >= 60 and scores['Extraversion'] >= 60:
            return "The Innovator - Creative, outgoing, and open to new experiences"
        
        # Low extraversion + high conscientiousness
        elif scores['Extraversion'] <= 40 and scores['Conscientiousness'] >= 60:
            return "The Analyst - Thoughtful, organized, and detail-oriented"
        
        # High agreeableness + low neuroticism
        elif scores['Agreeableness'] >= 70 and scores['Neuroticism'] <= 40:
            return "The Supporter - Caring, stable, and helpful to others"
        
        # High openness + low conscientiousness
        elif scores['Openness'] >= 60 and scores['Conscientiousness'] <= 40:
            return "The Creative - Imaginative, flexible, and spontaneous"
        
        # Low agreeableness + high conscientiousness
        elif scores['Agreeableness'] <= 40 and scores['Conscientiousness'] >= 60:
            return "The Director - Goal-focused, organized, and results-oriented"
        
        else:
            return "The Balanced - Well-rounded across personality dimensions"
    
    def get_trait_correlations(self, trait_scores):
        """Calculate correlations between traits for additional insights"""
        correlations = {}
        traits = list(trait_scores.keys())
        
        for i, trait1 in enumerate(traits):
            for trait2 in traits[i+1:]:
                score1 = trait_scores[trait1]
                score2 = trait_scores[trait2]
                
                # Simple correlation based on score similarity
                diff = abs(score1 - score2)
                correlation = max(0, 100 - diff) / 100
                
                correlations[f"{trait1}-{trait2}"] = round(correlation, 2)
        
        return correlations
    
    def generate_development_suggestions(self, trait_scores):
        """Generate personalized development suggestions"""
        suggestions = []
        
        for trait, score in trait_scores.items():
            if trait == "Openness" and score < 30:
                suggestions.append({
                    'trait': trait,
                    'suggestion': 'Try exploring new genres of books, music, or art. Consider taking a creative class or visiting museums.',
                    'difficulty': 'Easy'
                })
            elif trait == "Conscientiousness" and score < 30:
                suggestions.append({
                    'trait': trait,
                    'suggestion': 'Implement a daily planning routine. Use tools like calendars, to-do lists, and goal-setting frameworks.',
                    'difficulty': 'Medium'
                })
            elif trait == "Extraversion" and score < 30:
                suggestions.append({
                    'trait': trait,
                    'suggestion': 'Practice small social interactions. Join a club or group activity that aligns with your interests.',
                    'difficulty': 'Medium'
                })
            elif trait == "Agreeableness" and score > 80:
                suggestions.append({
                    'trait': trait,
                    'suggestion': 'Practice setting healthy boundaries. Learn to say no when necessary and advocate for your own needs.',
                    'difficulty': 'Medium'
                })
            elif trait == "Neuroticism" and score > 70:
                suggestions.append({
                    'trait': trait,
                    'suggestion': 'Develop stress management techniques like meditation, deep breathing, or regular exercise.',
                    'difficulty': 'Medium'
                })
        
        return suggestions
    
    def compare_with_norms(self, trait_scores):
        """Compare user scores with population norms"""
        # Population norms (approximate averages)
        population_norms = {
            'Openness': 50,
            'Conscientiousness': 50,
            'Extraversion': 50,
            'Agreeableness': 55,
            'Neuroticism': 45
        }
        
        comparisons = {}
        for trait, user_score in trait_scores.items():
            norm_score = population_norms.get(trait, 50)
            difference = user_score - norm_score
            
            if difference > 15:
                level = "Much Higher"
            elif difference > 5:
                level = "Higher"
            elif difference > -5:
                level = "Average"
            elif difference > -15:
                level = "Lower"
            else:
                level = "Much Lower"
            
            comparisons[trait] = {
                'user_score': user_score,
                'norm_score': norm_score,
                'difference': difference,
                'level': level
            }
        
        return comparisons
