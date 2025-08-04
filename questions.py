"""
Personality Test Questions
Contains the Big Five personality test questions based on established psychological research.
Each question is mapped to one of the five traits and marked for reverse scoring if applicable.
"""

PERSONALITY_QUESTIONS = [
    # Openness to Experience (6 questions)
    {
        'question': 'I am original, come up with new ideas.',
        'trait': 'openness',
        'reverse_scored': False
    },
    {
        'question': 'I value artistic, aesthetic experiences.',
        'trait': 'openness', 
        'reverse_scored': False
    },
    {
        'question': 'I have an active imagination.',
        'trait': 'openness',
        'reverse_scored': False
    },
    {
        'question': 'I prefer routine over variety.',
        'trait': 'openness',
        'reverse_scored': True
    },
    {
        'question': 'I enjoy thinking about abstract concepts.',
        'trait': 'openness',
        'reverse_scored': False
    },
    {
        'question': 'I am conventional, uncreative.',
        'trait': 'openness',
        'reverse_scored': True
    },
    
    # Conscientiousness (6 questions)
    {
        'question': 'I do a thorough job.',
        'trait': 'conscientiousness',
        'reverse_scored': False
    },
    {
        'question': 'I can be somewhat careless.',
        'trait': 'conscientiousness',
        'reverse_scored': True
    },
    {
        'question': 'I am a reliable worker.',
        'trait': 'conscientiousness',
        'reverse_scored': False
    },
    {
        'question': 'I tend to be disorganized.',
        'trait': 'conscientiousness',
        'reverse_scored': True
    },
    {
        'question': 'I persevere until the task is finished.',
        'trait': 'conscientiousness',
        'reverse_scored': False
    },
    {
        'question': 'I tend to be lazy.',
        'trait': 'conscientiousness',
        'reverse_scored': True
    },
    
    # Extraversion (6 questions)
    {
        'question': 'I am talkative.',
        'trait': 'extraversion',
        'reverse_scored': False
    },
    {
        'question': 'I tend to be quiet.',
        'trait': 'extraversion',
        'reverse_scored': True
    },
    {
        'question': 'I am full of energy.',
        'trait': 'extraversion',
        'reverse_scored': False
    },
    {
        'question': 'I generate a lot of enthusiasm.',
        'trait': 'extraversion',
        'reverse_scored': False
    },
    {
        'question': 'I tend to be reserved.',
        'trait': 'extraversion',
        'reverse_scored': True
    },
    {
        'question': 'I am outgoing, sociable.',
        'trait': 'extraversion',
        'reverse_scored': False
    },
    
    # Agreeableness (6 questions)
    {
        'question': 'I tend to find fault with others.',
        'trait': 'agreeableness',
        'reverse_scored': True
    },
    {
        'question': 'I am helpful and unselfish with others.',
        'trait': 'agreeableness',
        'reverse_scored': False
    },
    {
        'question': 'I start quarrels with others.',
        'trait': 'agreeableness',
        'reverse_scored': True
    },
    {
        'question': 'I have a forgiving nature.',
        'trait': 'agreeableness',
        'reverse_scored': False
    },
    {
        'question': 'I am generally trusting.',
        'trait': 'agreeableness',
        'reverse_scored': False
    },
    {
        'question': 'I can be cold and aloof.',
        'trait': 'agreeableness',
        'reverse_scored': True
    },
    
    # Neuroticism (6 questions)
    {
        'question': 'I can be tense.',
        'trait': 'neuroticism',
        'reverse_scored': False
    },
    {
        'question': 'I worry a lot.',
        'trait': 'neuroticism',
        'reverse_scored': False
    },
    {
        'question': 'I am relaxed, handle stress well.',
        'trait': 'neuroticism',
        'reverse_scored': True
    },
    {
        'question': 'I get nervous easily.',
        'trait': 'neuroticism',
        'reverse_scored': False
    },
    {
        'question': 'I remain calm in tense situations.',
        'trait': 'neuroticism',
        'reverse_scored': True
    },
    {
        'question': 'I can be moody.',
        'trait': 'neuroticism',
        'reverse_scored': False
    }
]

# Trait descriptions for results
TRAIT_DESCRIPTIONS = {
    'openness': {
        'name': 'Openness to Experience',
        'high': """
        You scored high on Openness to Experience. You are likely to be:
        
        • **Creative and imaginative** - You enjoy thinking outside the box and coming up with novel solutions
        • **Intellectually curious** - You have a strong desire to learn and explore new ideas
        • **Aesthetically appreciative** - You have an appreciation for art, beauty, and cultural experiences
        • **Open to new experiences** - You actively seek out new adventures and are comfortable with change
        • **Abstract thinking** - You enjoy pondering philosophical questions and complex concepts
        
        People with high openness tend to be innovative, adaptable, and intellectually engaged. You likely enjoy 
        creative pursuits, diverse experiences, and intellectual discussions.
        """,
        'moderate': """
        You scored moderately on Openness to Experience. You likely:
        
        • **Balance tradition and innovation** - You appreciate both familiar routines and occasional new experiences
        • **Selective curiosity** - You're interested in learning about topics that appeal to you personally
        • **Practical creativity** - You can be creative when the situation calls for it
        • **Measured approach to change** - You're open to change but prefer it to be gradual and well-planned
        
        You represent a balanced approach between openness and conventionality, adapting your openness 
        based on the situation and your personal interests.
        """,
        'low': """
        You scored lower on Openness to Experience. You are likely to be:
        
        • **Practical and realistic** - You prefer proven methods and concrete facts over abstract theories
        • **Traditional and conventional** - You value established ways of doing things and time-tested approaches
        • **Focused and consistent** - You prefer familiar routines and predictable environments
        • **Detail-oriented** - You excel at working with specific, concrete information
        • **Stable preferences** - You know what you like and tend to stick with it
        
        People with lower openness are often reliable, consistent, and excellent at executing established 
        procedures. You likely prefer stability and are skilled at practical problem-solving.
        """
    },
    'conscientiousness': {
        'name': 'Conscientiousness',
        'high': """
        You scored high on Conscientiousness. You are likely to be:
        
        • **Highly organized** - You maintain order in your environment and plan ahead effectively
        • **Reliable and dependable** - Others can count on you to follow through on commitments
        • **Goal-oriented** - You set clear objectives and work systematically to achieve them
        • **Self-disciplined** - You can resist temptations and stay focused on important tasks
        • **Detail-focused** - You pay attention to accuracy and quality in your work
        
        Highly conscientious people tend to be successful in academic and professional settings. You likely 
        excel at time management, meeting deadlines, and maintaining high standards.
        """,
        'moderate': """
        You scored moderately on Conscientiousness. You likely:
        
        • **Flexible organization** - You can be organized when needed but also adapt to changing circumstances
        • **Selective reliability** - You're dependable for things that matter most to you
        • **Balanced approach** - You can work hard when motivated but also know when to relax
        • **Situational planning** - You plan for important events but may be more spontaneous day-to-day
        
        You balance structure with flexibility, being able to adapt your level of organization and 
        planning based on the situation and importance of the task.
        """,
        'low': """
        You scored lower on Conscientiousness. You are likely to be:
        
        • **Spontaneous and flexible** - You prefer to keep your options open and adapt as situations arise
        • **Creative and innovative** - You may work better in environments that allow for improvisation
        • **Relaxed about details** - You focus on big-picture thinking rather than getting caught up in specifics
        • **Comfortable with ambiguity** - You can handle uncertain situations without feeling stressed
        • **Work in bursts** - You may be highly productive during periods of inspiration
        
        People with lower conscientiousness often bring creativity and adaptability to situations. You likely 
        thrive in dynamic environments and can think on your feet effectively.
        """
    },
    'extraversion': {
        'name': 'Extraversion',
        'high': """
        You scored high on Extraversion. You are likely to be:
        
        • **Socially energetic** - You gain energy from interacting with others and enjoy social gatherings
        • **Assertive and confident** - You're comfortable expressing your opinions and taking charge
        • **Enthusiastic** - You approach life with high energy and positive emotions
        • **Outgoing** - You easily strike up conversations and enjoy meeting new people
        • **Action-oriented** - You prefer active, stimulating environments and activities
        
        Highly extraverted people often excel in leadership roles, sales, and team-oriented environments. 
        You likely thrive in social situations and inspire others with your energy.
        """,
        'moderate': """
        You scored moderately on Extraversion. You likely:
        
        • **Situational sociability** - You enjoy social interaction but also value alone time
        • **Selective assertiveness** - You speak up when it matters but don't always need to be the center of attention
        • **Balanced energy** - You can be energetic in groups but also appreciate quiet activities
        • **Comfortable in various settings** - You adapt well to both social and solitary situations
        
        You represent an ambivert - someone who combines both extraverted and introverted tendencies, 
        adapting your social energy based on the situation and your current needs.
        """,
        'low': """
        You scored lower on Extraversion (higher on Introversion). You are likely to be:
        
        • **Reflective and thoughtful** - You prefer to think before speaking and process information internally
        • **Preference for smaller groups** - You enjoy intimate conversations more than large gatherings
        • **Independent** - You're comfortable working alone and don't always need external stimulation
        • **Deep relationships** - You prefer a few close friendships over many acquaintances
        • **Calm and reserved** - You maintain a steady, consistent energy level
        
        Introverted people often excel in roles requiring deep thinking, careful analysis, and one-on-one 
        interaction. You likely bring thoughtfulness and depth to your relationships and work.
        """
    },
    'agreeableness': {
        'name': 'Agreeableness',
        'high': """
        You scored high on Agreeableness. You are likely to be:
        
        • **Cooperative and helpful** - You enjoy working with others and supporting their success
        • **Trusting and optimistic** - You tend to see the best in people and give them the benefit of the doubt
        • **Compassionate** - You're sensitive to others' feelings and motivated to help those in need
        • **Diplomatic** - You prefer harmony and work to resolve conflicts peacefully
        • **Modest and humble** - You don't seek excessive attention and are comfortable sharing credit
        
        Highly agreeable people often excel in caregiving professions, teamwork, and community-building. 
        You likely create positive relationships and contribute to group harmony.
        """,
        'moderate': """
        You scored moderately on Agreeableness. You likely:
        
        • **Balanced cooperation** - You can work well with others while also advocating for your own interests
        • **Selective trust** - You're generally trusting but also appropriately cautious
        • **Situational helpfulness** - You help others when you can, but also maintain healthy boundaries
        • **Diplomatic when needed** - You can navigate conflicts but aren't afraid of necessary confrontations
        
        You balance concern for others with self-advocacy, being able to maintain relationships while 
        also standing up for your own needs and values when necessary.
        """,
        'low': """
        You scored lower on Agreeableness. You are likely to be:
        
        • **Independent and self-reliant** - You prefer to handle things yourself and value autonomy
        • **Competitive** - You're motivated to succeed and may enjoy competitive environments
        • **Direct and honest** - You speak your mind clearly, even when it might cause conflict
        • **Skeptical** - You question others' motives and prefer to verify information independently
        • **Results-focused** - You prioritize getting things done effectively over maintaining harmony
        
        People with lower agreeableness often excel in leadership roles, negotiation, and competitive fields. 
        You likely bring objectivity and strong advocacy skills to situations.
        """
    },
    'neuroticism': {
        'name': 'Neuroticism',
        'high': """
        You scored high on Neuroticism. You are likely to be:
        
        • **Emotionally sensitive** - You feel emotions deeply and may be more reactive to stress
        • **Highly aware** - You notice potential problems and risks that others might miss
        • **Motivated by concerns** - Your worry can drive you to prepare thoroughly and avoid problems
        • **Empathetic** - Your emotional sensitivity often makes you very understanding of others' feelings
        • **Detail-conscious** - You may notice emotional and social subtleties that others overlook
        
        While high neuroticism can involve challenges with stress, it often comes with increased empathy, 
        awareness, and motivation to address problems before they escalate.
        """,
        'moderate': """
        You scored moderately on Neuroticism. You likely:
        
        • **Balanced emotional responses** - You experience normal stress reactions without being overwhelmed
        • **Situational sensitivity** - You're appropriately concerned about important issues but don't worry excessively
        • **Adaptive coping** - You can handle stress reasonably well and bounce back from setbacks
        • **Realistic outlook** - You're neither overly optimistic nor pessimistic about challenges
        
        You maintain emotional stability while still being appropriately responsive to stressful situations, 
        representing a healthy balance of emotional awareness and resilience.
        """,
        'low': """
        You scored low on Neuroticism (high on Emotional Stability). You are likely to be:
        
        • **Emotionally stable** - You remain calm and composed even in stressful situations
        • **Resilient** - You bounce back quickly from setbacks and adapt well to change
        • **Optimistic** - You tend to expect positive outcomes and don't dwell on problems
        • **Stress-resistant** - You handle pressure well and rarely feel overwhelmed
        • **Even-tempered** - You maintain consistent moods and emotional reactions
        
        Low neuroticism (high emotional stability) is associated with strong mental health, effective 
        leadership, and the ability to perform well under pressure. You likely help others stay calm too.
        """
    }
}
