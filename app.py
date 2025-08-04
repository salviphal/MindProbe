import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json
import io
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from personality_test import PersonalityTest
from results_analyzer import ResultsAnalyzer
from mbti_analyzer import MBTIAnalyzer

# Configure page
st.set_page_config(
    page_title="Personality Test Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    """Main application function"""
    
    # Initialize session state
    if 'test_instance' not in st.session_state:
        st.session_state.test_instance = PersonalityTest()
    
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    
    if 'responses' not in st.session_state:
        st.session_state.responses = {}
    
    if 'test_completed' not in st.session_state:
        st.session_state.test_completed = False
    
    if 'results' not in st.session_state:
        st.session_state.results = None
    
    if 'user_info' not in st.session_state:
        st.session_state.user_info = {}
    
    if 'user_info_collected' not in st.session_state:
        st.session_state.user_info_collected = False
    
    # Sidebar navigation
    st.sidebar.title("🧠 Personality Test")
    st.sidebar.markdown("---")
    
    # Display progress if test is started
    if st.session_state.current_question > 0 and not st.session_state.test_completed:
        progress = st.session_state.current_question / len(st.session_state.test_instance.questions)
        st.sidebar.progress(progress)
        st.sidebar.write(f"Question {st.session_state.current_question} of {len(st.session_state.test_instance.questions)}")
    
    # Navigation buttons in sidebar
    if st.sidebar.button("🏠 Start Over"):
        reset_test()
        st.rerun()
    
    if st.session_state.test_completed:
        if st.sidebar.button("📊 View Results"):
            st.session_state.show_results = True
            st.rerun()
        
        if st.sidebar.button("📥 Export Results"):
            export_results()
    
    # Main content area
    if not st.session_state.user_info_collected:
        show_user_info_form()
    elif not st.session_state.test_completed:
        show_test_interface()
    else:
        show_results_interface()

def reset_test():
    """Reset all test-related session state"""
    st.session_state.current_question = 0
    st.session_state.responses = {}
    st.session_state.test_completed = False
    st.session_state.results = None
    st.session_state.user_info_collected = False
    st.session_state.user_info = {}
    if 'show_results' in st.session_state:
        del st.session_state.show_results

def show_user_info_form():
    """Display user information collection form"""
    st.title("👋 Welcome to Your Personality Journey!")
    st.markdown("### Let's get to know you better")
    
    st.markdown("""
    Before we begin your personality assessment, we'd like to collect some basic information 
    to provide you with more personalized results and recommendations.
    """)
    
    with st.form("user_info_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            first_name = st.text_input("First Name *", placeholder="Enter your first name")
            age = st.selectbox("Age Range", 
                options=["Select age range", "18-25", "26-35", "36-45", "46-55", "56-65", "66+"])
            occupation = st.selectbox("Occupation Field",
                options=["Select field", "Technology", "Healthcare", "Education", "Business", 
                        "Arts & Creative", "Science & Research", "Social Services", "Engineering",
                        "Legal", "Finance", "Student", "Retired", "Other"])
        
        with col2:
            last_name = st.text_input("Last Name", placeholder="Enter your last name (optional)")
            gender = st.selectbox("Gender (Optional)", 
                options=["Prefer not to say", "Female", "Male", "Non-binary", "Other"])
            education = st.selectbox("Education Level",
                options=["Select education", "High School", "Associate Degree", "Bachelor's Degree",
                        "Master's Degree", "Doctorate", "Professional Degree", "Other"])
        
        purpose = st.selectbox("What brings you here today?",
            options=["Select purpose", "Personal development", "Career guidance", "Self-awareness",
                    "Team building", "Academic research", "Just curious", "Other"])
        
        st.markdown("---")
        st.markdown("*Required fields are marked with *")
        
        submitted = st.form_submit_button("🚀 Continue to Personality Test", type="primary", use_container_width=True)
        
        if submitted:
            if first_name and age != "Select age range":
                st.session_state.user_info = {
                    'first_name': first_name,
                    'last_name': last_name,
                    'age': age,
                    'gender': gender,
                    'occupation': occupation,
                    'education': education,
                    'purpose': purpose,
                    'timestamp': datetime.now().isoformat()
                }
                st.session_state.user_info_collected = True
                st.success(f"Welcome {first_name}! Let's begin your personality assessment.")
                st.rerun()
            else:
                st.error("Please fill in all required fields (marked with *) before continuing.")

def show_test_interface():
    """Display the personality test interface"""
    if st.session_state.current_question == 0:
        # Welcome screen
        st.title("🧠 Big Five Personality Test")
        st.markdown("### Welcome to the Comprehensive Personality Assessment")
        
        st.markdown("""
        This scientifically-based personality test will help you understand your personality across five major dimensions:
        
        - **🌟 Openness to Experience**: Your openness to new ideas, creativity, and intellectual curiosity
        - **📋 Conscientiousness**: Your level of organization, responsibility, and self-discipline  
        - **👥 Extraversion**: Your tendency toward social interaction and external stimulation
        - **🤝 Agreeableness**: Your cooperation, trust, and consideration for others
        - **😰 Neuroticism**: Your emotional stability and stress management
        
        ### Instructions:
        - Answer all questions honestly for the most accurate results
        - There are **{} questions** in total
        - Each question has 5 response options from "Strongly Disagree" to "Strongly Agree"
        - The test takes approximately **5-10 minutes** to complete
        - You can navigate back to previous questions if needed
        """.format(len(st.session_state.test_instance.questions)))
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Begin Test", type="primary", use_container_width=True):
                st.session_state.current_question = 1
                st.rerun()
    
    else:
        # Test questions
        question_num = st.session_state.current_question
        question_data = st.session_state.test_instance.questions[question_num - 1]
        
        st.title(f"Question {question_num} of {len(st.session_state.test_instance.questions)}")
        
        # Progress bar
        progress = question_num / len(st.session_state.test_instance.questions)
        st.progress(progress)
        
        # Question
        st.markdown(f"### {question_data['question']}")
        
        # Response options
        response_options = [
            "Strongly Disagree",
            "Disagree", 
            "Neutral",
            "Agree",
            "Strongly Agree"
        ]
        
        # Get current response if exists
        current_response = st.session_state.responses.get(question_num, None)
        if current_response is not None:
            default_index = current_response - 1
        else:
            default_index = 2  # Default to neutral
        
        response = st.radio(
            "Select your response:",
            options=range(1, 6),
            format_func=lambda x: response_options[x-1],
            index=default_index,
            key=f"question_{question_num}"
        )
        
        # Store response
        st.session_state.responses[question_num] = response
        
        # Navigation buttons
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            if question_num > 1:
                if st.button("← Previous", use_container_width=True):
                    st.session_state.current_question -= 1
                    st.rerun()
        
        with col2:
            # Show completion status
            answered = len(st.session_state.responses)
            total = len(st.session_state.test_instance.questions)
            st.write(f"Answered: {answered}/{total}")
        
        with col3:
            if question_num < len(st.session_state.test_instance.questions):
                if st.button("Next →", type="primary", use_container_width=True):
                    st.session_state.current_question += 1
                    st.rerun()
            else:
                # Check if all questions are answered
                if len(st.session_state.responses) == len(st.session_state.test_instance.questions):
                    if st.button("📊 Complete Test", type="primary", use_container_width=True):
                        complete_test()
                        st.rerun()
                else:
                    st.error(f"Please answer all questions before completing the test. ({len(st.session_state.responses)}/{len(st.session_state.test_instance.questions)} answered)")

def complete_test():
    """Complete the test and calculate results"""
    analyzer = ResultsAnalyzer()
    mbti_analyzer = MBTIAnalyzer()
    
    # Calculate Big Five scores
    big_five_results = analyzer.calculate_scores(st.session_state.responses)
    
    # Determine MBTI type
    mbti_results = mbti_analyzer.determine_mbti_type(big_five_results['scores'])
    
    # Generate development suggestions
    development_suggestions = mbti_analyzer.generate_development_suggestions(
        mbti_results, big_five_results['scores']
    )
    
    # Get compatibility insights
    compatibility = mbti_analyzer.get_compatibility_insights(mbti_results['type'])
    
    # Combine all results
    st.session_state.results = {
        **big_five_results,
        'mbti': mbti_results,
        'development_suggestions': development_suggestions,
        'compatibility': compatibility
    }
    st.session_state.test_completed = True

def show_results_interface():
    """Display the test results"""
    if st.session_state.results is None:
        st.error("No results available. Please take the test first.")
        return
    
    user_name = st.session_state.user_info.get('first_name', 'User')
    st.title(f"🎉 {user_name}'s Personality Profile")
    st.markdown("### Congratulations on completing your comprehensive personality assessment!")
    
    results = st.session_state.results
    
    # Add MBTI section at the top
    if 'mbti' in results:
        mbti = results['mbti']
        st.markdown("---")
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"## 🎭 Your MBTI Type: **{mbti['type']}** - {mbti['name']}")
            st.markdown(f"*{mbti['description']}*")
            st.markdown(f"**Confidence Level:** {mbti['confidence']}%")
        
        with col2:
            st.markdown("### 🎯 Type Breakdown")
            for dimension, info in mbti['dimension_breakdown'].items():
                st.metric(
                    label=dimension,
                    value=info['preference'],
                    delta=f"{info['confidence']}% confidence"
                )
    
    # Overall summary
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Your Personality Profile")
        
        # Create playful radar chart
        traits = list(results['scores'].keys())
        values = list(results['scores'].values())
        
        # Define playful colors and emojis for each trait
        trait_colors = {
            'Openness': '#FF6B6B',          # Coral red
            'Conscientiousness': '#4ECDC4', # Turquoise
            'Extraversion': '#45B7D1',      # Sky blue
            'Agreeableness': '#96CEB4',     # Sage green
            'Neuroticism': '#FFEAA7'        # Soft yellow
        }
        
        trait_emojis = {
            'Openness': '🌟',
            'Conscientiousness': '📋',
            'Extraversion': '🎉',
            'Agreeableness': '🤝',
            'Neuroticism': '😌'
        }
        
        # Add emojis to trait names
        enhanced_traits = [f"{trait_emojis.get(trait, '')} {trait}" for trait in traits]
        
        fig = go.Figure()
        
        # Add the main radar trace with gradient effect
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=enhanced_traits,
            fill='toself',
            name='Your Personality',
            line=dict(color='rgb(75, 0, 130)', width=3),  # Indigo line
            fillcolor='rgba(138, 43, 226, 0.15)',  # Light purple fill
            marker=dict(
                size=12,
                color=values,
                colorscale='Viridis',
                showscale=False,
                line=dict(color='white', width=2)
            ),
            hovertemplate='<b>%{theta}</b><br>Score: %{r}/100<extra></extra>'
        ))
        
        # Add reference circles for better visualization
        for score in [25, 50, 75]:
            fig.add_trace(go.Scatterpolar(
                r=[score] * len(traits),
                theta=enhanced_traits,
                mode='lines',
                line=dict(color='rgba(128, 128, 128, 0.2)', width=1, dash='dot'),
                showlegend=False,
                hoverinfo='skip'
            ))
        
        fig.update_layout(
            polar=dict(
                bgcolor='rgba(240, 248, 255, 0.8)',  # Light blue background
                radialaxis=dict(
                    visible=True,
                    range=[0, 100],
                    tickfont=dict(size=12, color='#2C3E50'),
                    gridcolor='rgba(128, 128, 128, 0.3)',
                    linecolor='rgba(128, 128, 128, 0.3)'
                ),
                angularaxis=dict(
                    tickfont=dict(size=14, color='#2C3E50', family='Arial Black'),
                    gridcolor='rgba(128, 128, 128, 0.3)',
                    linecolor='rgba(128, 128, 128, 0.3)'
                )
            ),
            showlegend=False,
            title=dict(
                text="🧠 Your Personality Profile 🎨",
                font=dict(size=20, color='#2C3E50', family='Arial Black'),
                x=0.5
            ),
            height=550,
            paper_bgcolor='rgba(255, 255, 255, 0.9)',
            plot_bgcolor='rgba(255, 255, 255, 0.9)',
            font=dict(family='Arial', size=12, color='#2C3E50')
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📊 Quick Summary")
        
        trait_emojis = {
            'Openness': '🌟',
            'Conscientiousness': '📋',
            'Extraversion': '🎉',
            'Agreeableness': '🤝',
            'Neuroticism': '😌'
        }
        
        for trait, score in results['scores'].items():
            level = get_score_level(score)
            emoji = trait_emojis.get(trait, '')
            
            # Create colorful metric display
            if score >= 80:
                delta_color = "normal"
                level_emoji = "🔥"
            elif score >= 60:
                delta_color = "normal"
                level_emoji = "⭐"
            elif score >= 40:
                delta_color = "off"
                level_emoji = "⚡"
            elif score >= 20:
                delta_color = "inverse"
                level_emoji = "🔹"
            else:
                delta_color = "inverse"
                level_emoji = "💙"
            
            st.metric(
                label=f"{emoji} {trait}",
                value=f"{score}/100",
                delta=f"{level_emoji} {level}",
                delta_color=delta_color
            )
        
        st.markdown(f"🕒 **Completed:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        st.markdown("✨ **Your unique personality snapshot!**")
    
    # Detailed trait descriptions
    st.markdown("---")
    st.markdown("### Detailed Trait Analysis")
    
    for trait, score in results['scores'].items():
        with st.expander(f"{trait}: {score}/100 - {get_score_level(score)}"):
            description = results['descriptions'][trait]
            
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(description)
            
            with col2:
                # Mini playful bar chart for this trait
                trait_colors = {
                    'Openness': '#FF6B6B',
                    'Conscientiousness': '#4ECDC4',
                    'Extraversion': '#45B7D1',
                    'Agreeableness': '#96CEB4',
                    'Neuroticism': '#FFEAA7'
                }
                
                trait_emojis = {
                    'Openness': '🌟',
                    'Conscientiousness': '📋',
                    'Extraversion': '🎉',
                    'Agreeableness': '🤝',
                    'Neuroticism': '😌'
                }
                
                color = trait_colors.get(trait, '#0078ff')
                emoji = trait_emojis.get(trait, '')
                
                fig_bar = go.Figure()
                fig_bar.add_trace(go.Bar(
                    x=[f"{emoji} {trait}"],
                    y=[score],
                    marker=dict(
                        color=color,
                        line=dict(color='white', width=2),
                        pattern=dict(
                            shape='',
                            bgcolor=color,
                            fgcolor='white'
                        )
                    ),
                    text=[f"{score}"],
                    textposition='inside',
                    textfont=dict(size=16, color='white', family='Arial Black'),
                    hovertemplate=f'<b>{trait}</b><br>Score: {score}/100<extra></extra>'
                ))
                
                fig_bar.update_layout(
                    title=dict(
                        text=f"{emoji} {trait}",
                        font=dict(size=14, color='#2C3E50', family='Arial Black')
                    ),
                    yaxis=dict(
                        range=[0, 100],
                        tickfont=dict(size=10, color='#2C3E50'),
                        gridcolor='rgba(128, 128, 128, 0.2)'
                    ),
                    xaxis=dict(
                        tickfont=dict(size=10, color='#2C3E50')
                    ),
                    height=200,
                    showlegend=False,
                    paper_bgcolor='rgba(255, 255, 255, 0.9)',
                    plot_bgcolor='rgba(255, 255, 255, 0.9)',
                    margin=dict(l=20, r=20, t=40, b=20)
                )
                st.plotly_chart(fig_bar, use_container_width=True)
    
    # MBTI Detailed Analysis
    if 'mbti' in results:
        mbti = results['mbti']
        st.markdown("---")
        st.markdown("### 🎭 MBTI Detailed Analysis")
        
        tab1, tab2, tab3, tab4 = st.tabs(["💪 Strengths", "⚠️ Growth Areas", "💼 Career Matches", "🌟 Famous People"])
        
        with tab1:
            st.markdown("#### Your Natural Strengths:")
            for strength in mbti['strengths']:
                st.markdown(f"• **{strength}**")
        
        with tab2:
            st.markdown("#### Areas for Development:")
            for weakness in mbti['weaknesses']:
                st.markdown(f"• {weakness}")
        
        with tab3:
            st.markdown("#### Ideal Career Paths:")
            for career in mbti['careers']:
                st.markdown(f"• {career}")
        
        with tab4:
            st.markdown("#### Famous People with Your Type:")
            for person in mbti['famous_people']:
                st.markdown(f"• {person}")
    
    # Development Suggestions
    st.markdown("---")
    st.markdown("### 🚀 Personalized Development Plan")
    
    if 'development_suggestions' in results:
        for suggestion in results['development_suggestions']:
            priority_color = {
                'High': '🔴',
                'Medium': '🟡',
                'Low': '🟢'
            }.get(suggestion['priority'], '⚪')
            
            st.markdown(f"""
            **{priority_color} {suggestion['category']} ({suggestion['priority']} Priority)**
            
            {suggestion['suggestion']}
            """)
            st.markdown("---")
    
    # Big Five Recommendations
    big_five_recommendations = generate_recommendations(results['scores'])
    if big_five_recommendations:
        st.markdown("### 📈 Big Five Development Tips")
        for rec in big_five_recommendations:
            st.info(rec)
    
    # Action buttons
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Retake Test", use_container_width=True):
            reset_test()
            st.rerun()
    
    with col2:
        if st.button("📥 Export Results", use_container_width=True):
            export_results()
    
    with col3:
        if st.button("📊 Compare with Average", use_container_width=True):
            show_comparison()

def get_score_level(score):
    """Get descriptive level for a score"""
    if score >= 80:
        return "Very High"
    elif score >= 60:
        return "High"
    elif score >= 40:
        return "Moderate"
    elif score >= 20:
        return "Low"
    else:
        return "Very Low"

def generate_recommendations(scores):
    """Generate personalized recommendations based on scores"""
    recommendations = []
    
    for trait, score in scores.items():
        if trait == "Openness" and score < 40:
            recommendations.append("💡 Consider exploring new hobbies, reading diverse genres, or taking up creative activities to enhance your openness to experience.")
        elif trait == "Conscientiousness" and score < 40:
            recommendations.append("📅 Try implementing organizational tools like planners, setting specific goals, and creating structured routines to improve conscientiousness.")
        elif trait == "Extraversion" and score < 40:
            recommendations.append("👥 If you'd like to be more social, consider joining clubs, attending networking events, or practicing small talk in comfortable settings.")
        elif trait == "Agreeableness" and score > 80:
            recommendations.append("⚖️ While your high agreeableness is wonderful, remember to set healthy boundaries and advocate for your own needs too.")
        elif trait == "Neuroticism" and score > 60:
            recommendations.append("🧘 Consider stress management techniques like meditation, regular exercise, or speaking with a counselor to help manage emotional stress.")
    
    if not recommendations:
        recommendations.append("🌟 Your personality profile shows a well-balanced set of traits. Continue developing your strengths while staying aware of areas for growth.")
    
    return recommendations

def show_comparison():
    """Show comparison with population averages"""
    if st.session_state.results is None:
        return
    
    st.markdown("### Comparison with Population Average")
    
    # Population averages (typical Big Five averages)
    pop_averages = {
        "Openness": 50,
        "Conscientiousness": 50,
        "Extraversion": 50,
        "Agreeableness": 60,
        "Neuroticism": 40
    }
    
    comparison_data = []
    for trait in st.session_state.results['scores'].keys():
        comparison_data.append({
            'Trait': trait,
            'Your Score': st.session_state.results['scores'][trait],
            'Population Average': pop_averages[trait],
            'Difference': st.session_state.results['scores'][trait] - pop_averages[trait]
        })
    
    df = pd.DataFrame(comparison_data)
    
    # Create playful comparison chart
    trait_colors = {
        'Openness': '#FF6B6B',
        'Conscientiousness': '#4ECDC4',
        'Extraversion': '#45B7D1',
        'Agreeableness': '#96CEB4',
        'Neuroticism': '#FFEAA7'
    }
    
    trait_emojis = {
        'Openness': '🌟',
        'Conscientiousness': '📋',
        'Extraversion': '🎉',
        'Agreeableness': '🤝',
        'Neuroticism': '😌'
    }
    
    # Add emojis to trait names for the chart
    enhanced_trait_names = [f"{trait_emojis.get(trait, '')} {trait}" for trait in df['Trait']]
    trait_chart_colors = [trait_colors.get(trait, '#0078ff') for trait in df['Trait']]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='🎯 Your Score',
        x=enhanced_trait_names,
        y=df['Your Score'],
        marker=dict(
            color=trait_chart_colors,
            line=dict(color='white', width=2)
        ),
        text=df['Your Score'],
        textposition='outside',
        textfont=dict(size=12, color='#2C3E50', family='Arial Black'),
        hovertemplate='<b>Your Score</b><br>%{x}: %{y}/100<extra></extra>'
    ))
    
    fig.add_trace(go.Bar(
        name='📊 Population Average',
        x=enhanced_trait_names,
        y=df['Population Average'],
        marker=dict(
            color='rgba(128, 128, 128, 0.6)',
            line=dict(color='white', width=2),
            pattern=dict(shape='/', fgcolor='white', bgcolor='rgba(128, 128, 128, 0.6)')
        ),
        text=df['Population Average'],
        textposition='outside',
        textfont=dict(size=12, color='#2C3E50'),
        hovertemplate='<b>Population Average</b><br>%{x}: %{y}/100<extra></extra>'
    ))
    
    fig.update_layout(
        barmode='group',
        title=dict(
            text='🎯 Your Scores vs 📊 Population Average',
            font=dict(size=18, color='#2C3E50', family='Arial Black'),
            x=0.5
        ),
        yaxis=dict(
            title='Score (0-100)',
            titlefont=dict(size=14, color='#2C3E50', family='Arial Black'),
            tickfont=dict(size=12, color='#2C3E50'),
            gridcolor='rgba(128, 128, 128, 0.2)'
        ),
        xaxis=dict(
            tickfont=dict(size=12, color='#2C3E50'),
            tickangle=0
        ),
        height=450,
        paper_bgcolor='rgba(255, 255, 255, 0.9)',
        plot_bgcolor='rgba(255, 255, 255, 0.9)',
        legend=dict(
            font=dict(size=12, color='#2C3E50', family='Arial Black'),
            bgcolor='rgba(255, 255, 255, 0.8)'
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show differences
    st.markdown("### Score Differences")
    for _, row in df.iterrows():
        diff = row['Difference']
        if diff > 10:
            st.success(f"**{row['Trait']}**: {diff:+.0f} points above average")
        elif diff < -10:
            st.warning(f"**{row['Trait']}**: {diff:+.0f} points below average")
        else:
            st.info(f"**{row['Trait']}**: {diff:+.0f} points (near average)")

def create_pdf_report():
    """Create a comprehensive PDF report of personality test results"""
    if st.session_state.results is None:
        return None
    
    # Create a BytesIO buffer to store PDF
    buffer = io.BytesIO()
    
    # Create PDF document
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        textColor=colors.darkblue
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    # Get data
    results = st.session_state.results
    user_info = st.session_state.user_info
    user_name = f"{user_info.get('first_name', '')} {user_info.get('last_name', '')}".strip()
    if not user_name:
        user_name = "User"
    
    # Title page
    story.append(Paragraph(f"Personality Assessment Report", title_style))
    story.append(Paragraph(f"for {user_name}", styles['Heading2']))
    story.append(Spacer(1, 20))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", styles['Normal']))
    story.append(Spacer(1, 40))
    
    # User Information
    story.append(Paragraph("Personal Information", heading_style))
    user_data = [
        ['Name:', user_name],
        ['Age:', user_info.get('age', 'Not specified')],
        ['Gender:', user_info.get('gender', 'Not specified')],
        ['Occupation:', user_info.get('occupation', 'Not specified')],
        ['Education:', user_info.get('education', 'Not specified')],
        ['Purpose:', user_info.get('purpose', 'Not specified')]
    ]
    
    user_table = Table(user_data, colWidths=[2*inch, 4*inch])
    user_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5)
    ]))
    story.append(user_table)
    story.append(Spacer(1, 30))
    
    # MBTI Results
    if 'mbti' in results:
        mbti = results['mbti']
        story.append(Paragraph("MBTI Personality Type", heading_style))
        story.append(Paragraph(f"<b>{mbti['type']} - {mbti['name']}</b>", styles['Normal']))
        story.append(Paragraph(f"Confidence Level: {mbti['confidence']}%", styles['Normal']))
        story.append(Spacer(1, 10))
        story.append(Paragraph(mbti['description'], styles['Normal']))
        story.append(Spacer(1, 20))
        
        # MBTI Breakdown
        mbti_data = [['Dimension', 'Preference', 'Confidence']]
        for dimension, info in mbti['dimension_breakdown'].items():
            mbti_data.append([dimension, info['preference'], f"{info['confidence']}%"])
        
        mbti_table = Table(mbti_data, colWidths=[2*inch, 1.5*inch, 1.5*inch])
        mbti_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(mbti_table)
        story.append(Spacer(1, 30))
    
    # Big Five Scores
    story.append(Paragraph("Big Five Personality Scores", heading_style))
    scores_data = [['Trait', 'Score', 'Level']]
    for trait, score in results['scores'].items():
        level = get_score_level(score)
        scores_data.append([trait, f"{score}/100", level])
    
    scores_table = Table(scores_data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
    scores_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(scores_table)
    story.append(Spacer(1, 30))
    
    # MBTI Strengths and Career Matches
    if 'mbti' in results:
        mbti = results['mbti']
        
        story.append(Paragraph("Key Strengths", heading_style))
        for strength in mbti['strengths'][:5]:  # Limit to top 5
            story.append(Paragraph(f"• {strength}", styles['Normal']))
        story.append(Spacer(1, 20))
        
        story.append(Paragraph("Recommended Career Paths", heading_style))
        for career in mbti['careers'][:6]:  # Limit to top 6
            story.append(Paragraph(f"• {career}", styles['Normal']))
        story.append(Spacer(1, 30))
    
    # Development Suggestions
    if 'development_suggestions' in results:
        story.append(Paragraph("Personal Development Recommendations", heading_style))
        for suggestion in results['development_suggestions']:
            priority_text = f"[{suggestion['priority']} Priority]"
            story.append(Paragraph(f"<b>{suggestion['category']} {priority_text}</b>", styles['Normal']))
            story.append(Paragraph(suggestion['suggestion'], styles['Normal']))
            story.append(Spacer(1, 10))
    
    # Footer
    story.append(Spacer(1, 30))
    story.append(Paragraph("---", styles['Normal']))
    story.append(Paragraph("This report is generated based on scientifically validated personality assessments.", styles['Italic']))
    story.append(Paragraph("For questions or further analysis, please consult with a qualified professional.", styles['Italic']))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer

def export_results():
    """Export results as PDF"""
    if st.session_state.results is None:
        st.error("No results to export")
        return
    
    # Create PDF
    pdf_buffer = create_pdf_report()
    if pdf_buffer is None:
        st.error("Failed to create PDF report")
        return
    
    user_name = st.session_state.user_info.get('first_name', 'User')
    filename = f"personality_report_{user_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    
    st.download_button(
        label="📥 Download Comprehensive PDF Report",
        data=pdf_buffer,
        file_name=filename,
        mime="application/pdf"
    )
    
    st.success("PDF report generated successfully! Click the download button above to save it.")

if __name__ == "__main__":
    main()
