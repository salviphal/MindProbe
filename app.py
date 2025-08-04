import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json
from personality_test import PersonalityTest
from results_analyzer import ResultsAnalyzer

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
    if not st.session_state.test_completed:
        show_test_interface()
    else:
        show_results_interface()

def reset_test():
    """Reset all test-related session state"""
    st.session_state.current_question = 0
    st.session_state.responses = {}
    st.session_state.test_completed = False
    st.session_state.results = None
    if 'show_results' in st.session_state:
        del st.session_state.show_results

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
    st.session_state.results = analyzer.calculate_scores(st.session_state.responses)
    st.session_state.test_completed = True

def show_results_interface():
    """Display the test results"""
    if st.session_state.results is None:
        st.error("No results available. Please take the test first.")
        return
    
    st.title("🎉 Your Personality Test Results")
    st.markdown("### Congratulations on completing the Big Five Personality Assessment!")
    
    results = st.session_state.results
    
    # Overall summary
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Your Personality Profile")
        
        # Create radar chart
        traits = list(results['scores'].keys())
        values = list(results['scores'].values())
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=traits,
            fill='toself',
            name='Your Scores',
            line_color='rgb(0, 123, 255)',
            fillcolor='rgba(0, 123, 255, 0.3)'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=False,
            title="Your Big Five Personality Profile",
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Quick Summary")
        for trait, score in results['scores'].items():
            level = get_score_level(score)
            st.metric(trait, f"{score}/100", level)
        
        st.markdown(f"**Test completed:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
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
                # Mini bar chart for this trait
                fig_bar = px.bar(
                    x=[trait],
                    y=[score],
                    title=f"{trait} Score",
                    range_y=[0, 100],
                    color_discrete_sequence=['#0078ff']
                )
                fig_bar.update_layout(height=200, showlegend=False)
                st.plotly_chart(fig_bar, use_container_width=True)
    
    # Recommendations
    st.markdown("---")
    st.markdown("### Personal Development Recommendations")
    
    recommendations = generate_recommendations(results['scores'])
    for rec in recommendations:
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
    
    # Create comparison chart
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        name='Your Score',
        x=df['Trait'],
        y=df['Your Score'],
        marker_color='rgb(0, 123, 255)'
    ))
    
    fig.add_trace(go.Bar(
        name='Population Average',
        x=df['Trait'],
        y=df['Population Average'],
        marker_color='rgb(108, 117, 125)'
    ))
    
    fig.update_layout(
        barmode='group',
        title='Your Scores vs Population Average',
        yaxis_title='Score (0-100)',
        height=400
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

def export_results():
    """Export results as JSON"""
    if st.session_state.results is None:
        st.error("No results to export")
        return
    
    export_data = {
        'test_date': datetime.now().isoformat(),
        'scores': st.session_state.results['scores'],
        'responses': st.session_state.responses
    }
    
    json_string = json.dumps(export_data, indent=2)
    
    st.download_button(
        label="📥 Download Results (JSON)",
        data=json_string,
        file_name=f"personality_test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )
    
    st.success("Results exported successfully!")

if __name__ == "__main__":
    main()
