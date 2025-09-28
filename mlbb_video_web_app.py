"""
Web Interface for MLBB Video Analysis
Streamlit-based application for easy video upload and analysis
"""

import streamlit as st
import os
import tempfile
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime
import base64

# Import our analyzer
try:
    from mlbb_video_analyzer import MLBBVideoAnalyzer
except ImportError:
    st.error("Please ensure mlbb_video_analyzer.py is in the same directory")
    st.stop()

# Page configuration
st.set_page_config(
    page_title="MLBB Video Analysis",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #007bff;
        margin: 0.5rem 0;
    }
    
    .insight-card {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    
    .vulnerability-high {
        background: #f8d7da;
        border-left: 4px solid #dc3545;
    }
    
    .vulnerability-medium {
        background: #fff3cd;
        border-left: 4px solid #ffc107;
    }
    
    .vulnerability-low {
        background: #d1ecf1;
        border-left: 4px solid #17a2b8;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎮 Mobile Legends Bang Bang</h1>
        <h2>🎯 Video Analysis System</h2>
        <p>Football-style tactical analysis for MLBB highlights</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("📋 Analysis Options")
        
        # File upload
        uploaded_file = st.file_uploader(
            "Upload MLBB Video",
            type=['mp4', 'avi', 'mov', 'mkv'],
            help="Upload your Mobile Legends highlight video for analysis"
        )
        
        # Hero data upload
        hero_data_file = st.file_uploader(
            "Hero Statistics (Optional)",
            type=['csv'],
            help="Upload hero statistics CSV for enhanced analysis"
        )
        
        # Analysis settings
        st.subheader("⚙️ Settings")
        
        analysis_depth = st.selectbox(
            "Analysis Depth",
            ["Quick", "Standard", "Comprehensive"],
            index=1,
            help="Choose analysis depth vs processing time"
        )
        
        include_visualizations = st.checkbox(
            "Generate Visualizations",
            value=True,
            help="Create charts and graphs"
        )
        
        include_recommendations = st.checkbox(
            "Include Recommendations",
            value=True,
            help="Generate tactical recommendations"
        )
    
    # Main content
    if uploaded_file is not None:
        # Process the uploaded video
        process_video(uploaded_file, hero_data_file, analysis_depth, 
                     include_visualizations, include_recommendations)
    else:
        # Show demo and instructions
        show_demo_interface()

def process_video(uploaded_file, hero_data_file, analysis_depth, 
                 include_visualizations, include_recommendations):
    """Process the uploaded video"""
    
    st.header("🎬 Video Analysis")
    
    # Create temporary files
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_video:
        tmp_video.write(uploaded_file.read())
        video_path = tmp_video.name
    
    hero_data_path = None
    if hero_data_file is not None:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.csv') as tmp_hero:
            tmp_hero.write(hero_data_file.read())
            hero_data_path = tmp_hero.name
    
    # Show video info
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.video(uploaded_file)
    
    with col2:
        st.markdown("### 📊 Video Information")
        st.write(f"**Filename:** {uploaded_file.name}")
        st.write(f"**Size:** {uploaded_file.size / (1024*1024):.1f} MB")
        st.write(f"**Analysis Depth:** {analysis_depth}")
    
    # Run analysis
    if st.button("🚀 Start Analysis", type="primary"):
        with st.spinner("🎯 Analyzing video... This may take a few minutes."):
            try:
                # Initialize analyzer
                analyzer = MLBBVideoAnalyzer(hero_data_path=hero_data_path)
                
                # Run analysis
                results = analyzer.analyze_video(video_path)
                
                # Display results
                display_analysis_results(results, include_visualizations, include_recommendations)
                
            except Exception as e:
                st.error(f"❌ Analysis failed: {str(e)}")
                st.exception(e)
            
            finally:
                # Clean up temporary files
                try:
                    os.unlink(video_path)
                    if hero_data_path:
                        os.unlink(hero_data_path)
                except:
                    pass

def display_analysis_results(results, include_visualizations, include_recommendations):
    """Display the analysis results"""
    
    st.success("✅ Analysis completed successfully!")
    
    # Summary metrics
    st.header("📊 Analysis Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Events Detected",
            results['summary']['total_events'],
            help="Total game events identified"
        )
    
    with col2:
        st.metric(
            "Tactical Insights",
            results['summary']['total_insights'],
            help="Strategic insights generated"
        )
    
    with col3:
        st.metric(
            "Risk Level",
            f"{results['summary']['average_risk_level']:.2f}",
            help="Average positioning risk (0-1)"
        )
    
    with col4:
        st.metric(
            "Duration",
            f"{results['video_info']['duration']:.1f}s",
            help="Video duration analyzed"
        )
    
    # Key insights
    st.header("🔍 Key Findings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏗️ Dominant Formation")
        st.info(f"**{results['summary']['dominant_formation']}**")
        
        st.subheader("⚠️ Top Vulnerabilities")
        for i, vuln in enumerate(results['summary']['key_vulnerabilities'], 1):
            st.markdown(f"**{i}.** {vuln}")
    
    with col2:
        if include_recommendations and results.get('recommendations'):
            st.subheader("💡 Recommendations")
            for i, rec in enumerate(results['recommendations'], 1):
                st.markdown(f"**{i}.** {rec}")
    
    # Detailed analysis tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Events", "🎯 Positioning", "🧠 Insights", "📊 Statistics"])
    
    with tab1:
        display_event_analysis(results)
    
    with tab2:
        display_positioning_analysis(results)
    
    with tab3:
        display_tactical_insights(results)
    
    with tab4:
        if include_visualizations:
            display_visualizations(results)
    
    # Download results
    st.header("📥 Download Results")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # JSON download
        json_str = json.dumps(results, indent=2, default=str)
        st.download_button(
            "📄 Download JSON Report",
            json_str,
            file_name=f"mlbb_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )
    
    with col2:
        # Summary download
        summary_text = generate_text_summary(results)
        st.download_button(
            "📝 Download Text Summary",
            summary_text,
            file_name=f"mlbb_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain"
        )

def display_event_analysis(results):
    """Display event analysis"""
    st.subheader("🎯 Game Events Analysis")
    
    if results['event_analysis'].get('event_distribution'):
        # Event distribution chart
        event_data = results['event_analysis']['event_distribution']
        
        fig = px.pie(
            values=list(event_data.values()),
            names=list(event_data.keys()),
            title="Event Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Event timeline
        if results.get('detailed_events'):
            events_df = pd.DataFrame(results['detailed_events'])
            
            fig = px.scatter(
                events_df,
                x='timestamp',
                y='event_type',
                size='impact_score',
                color='confidence',
                title="Event Timeline",
                labels={'timestamp': 'Time (seconds)', 'event_type': 'Event Type'}
            )
            st.plotly_chart(fig, use_container_width=True)

def display_positioning_analysis(results):
    """Display positioning analysis"""
    st.subheader("🎯 Team Positioning Analysis")
    
    pos_stats = results.get('positioning_analysis', {})
    
    if pos_stats.get('formation_distribution'):
        # Formation usage
        formation_data = pos_stats['formation_distribution']
        
        fig = px.bar(
            x=list(formation_data.keys()),
            y=list(formation_data.values()),
            title="Formation Usage",
            labels={'x': 'Formation Type', 'y': 'Usage Count'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    if pos_stats.get('map_control_average'):
        # Map control radar chart
        map_control = pos_stats['map_control_average']
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=list(map_control.values()),
            theta=list(map_control.keys()),
            fill='toself',
            name='Map Control'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )),
            showlegend=True,
            title="Average Map Control"
        )
        
        st.plotly_chart(fig, use_container_width=True)

def display_tactical_insights(results):
    """Display tactical insights"""
    st.subheader("🧠 Tactical Insights & Vulnerabilities")
    
    insights = results.get('detailed_insights', [])
    
    if insights:
        # Group insights by severity
        high_severity = [i for i in insights if i['severity'] == 'high']
        medium_severity = [i for i in insights if i['severity'] == 'medium']
        low_severity = [i for i in insights if i['severity'] == 'low']
        
        # High severity insights
        if high_severity:
            st.markdown("### 🔴 High Priority Issues")
            for insight in high_severity:
                st.markdown(f"""
                <div class="insight-card vulnerability-high">
                    <strong>{insight['insight_type'].title()}:</strong> {insight['description']}<br>
                    <strong>Recommendation:</strong> {insight['recommendation']}<br>
                    <small>Time: {insight['timestamp']:.1f}s | Heroes: {', '.join(insight['affected_heroes'])}</small>
                </div>
                """, unsafe_allow_html=True)
        
        # Medium severity insights
        if medium_severity:
            st.markdown("### 🟡 Medium Priority Issues")
            for insight in medium_severity:
                st.markdown(f"""
                <div class="insight-card vulnerability-medium">
                    <strong>{insight['insight_type'].title()}:</strong> {insight['description']}<br>
                    <strong>Recommendation:</strong> {insight['recommendation']}<br>
                    <small>Time: {insight['timestamp']:.1f}s | Heroes: {', '.join(insight['affected_heroes'])}</small>
                </div>
                """, unsafe_allow_html=True)
        
        # Low severity insights
        if low_severity:
            st.markdown("### 🔵 Low Priority Issues")
            for insight in low_severity:
                st.markdown(f"""
                <div class="insight-card vulnerability-low">
                    <strong>{insight['insight_type'].title()}:</strong> {insight['description']}<br>
                    <strong>Recommendation:</strong> {insight['recommendation']}<br>
                    <small>Time: {insight['timestamp']:.1f}s | Heroes: {', '.join(insight['affected_heroes'])}</small>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("No specific tactical insights detected in this video.")

def display_visualizations(results):
    """Display additional visualizations"""
    st.subheader("📊 Statistical Analysis")
    
    # Create comprehensive dashboard
    tactical_insights = results.get('tactical_insights', {})
    
    if tactical_insights.get('severity_distribution'):
        col1, col2 = st.columns(2)
        
        with col1:
            # Severity distribution
            severity_data = tactical_insights['severity_distribution']
            colors = {'high': '#dc3545', 'medium': '#ffc107', 'low': '#17a2b8'}
            
            fig = px.bar(
                x=list(severity_data.keys()),
                y=list(severity_data.values()),
                title="Issue Severity Distribution",
                color=list(severity_data.keys()),
                color_discrete_map=colors
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Insight type distribution
            if tactical_insights.get('insight_type_distribution'):
                type_data = tactical_insights['insight_type_distribution']
                
                fig = px.pie(
                    values=list(type_data.values()),
                    names=list(type_data.keys()),
                    title="Insight Type Distribution"
                )
                st.plotly_chart(fig, use_container_width=True)

def show_demo_interface():
    """Show demo interface when no video is uploaded"""
    
    st.header("🎮 Welcome to MLBB Video Analysis")
    
    st.markdown("""
    ### 🚀 Features
    
    Our advanced video analysis system provides **football-style tactical analysis** for Mobile Legends Bang Bang highlights:
    
    #### 🎯 **Event Detection**
    - Teamfights, ganks, and objective attempts
    - Hero positioning and movement patterns
    - Skill usage and combo execution
    
    #### 🏗️ **Tactical Analysis**
    - Team formations and positioning
    - Map control assessment
    - Risk level evaluation
    
    #### ⚠️ **Vulnerability Assessment**
    - Positioning weaknesses
    - Timing issues
    - Draft composition analysis
    
    #### 💡 **Strategic Insights**
    - Actionable recommendations
    - Counter-strategy suggestions
    - Macro decision optimization
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📊 **Analysis Output**
        - Comprehensive tactical report
        - Visual charts and graphs
        - Timeline of key events
        - Downloadable results
        """)
    
    with col2:
        st.markdown("""
        ### 🎬 **Supported Formats**
        - MP4, AVI, MOV, MKV
        - Any resolution/quality
        - Highlight clips or full matches
        - Mobile or PC recordings
        """)
    
    # Demo section
    st.header("🎪 Try the Demo")
    
    if st.button("🎬 Run Demo Analysis", type="primary"):
        with st.spinner("Running demo analysis..."):
            try:
                # Import and run demo
                from demo_video_analysis import run_demo_analysis
                success = run_demo_analysis()
                
                if success:
                    st.success("✅ Demo completed! Check your project folder for results.")
                else:
                    st.error("❌ Demo failed. Please check the console for details.")
                    
            except Exception as e:
                st.error(f"Demo error: {str(e)}")
    
    st.markdown("""
    ---
    ### 📚 **How to Use**
    
    1. **Upload Video**: Use the sidebar to upload your MLBB highlight
    2. **Optional**: Upload hero statistics CSV for enhanced analysis
    3. **Configure**: Choose analysis depth and options
    4. **Analyze**: Click "Start Analysis" and wait for results
    5. **Review**: Explore the tactical insights and recommendations
    6. **Download**: Save the analysis report for future reference
    
    **💡 Tip**: For best results, upload clear gameplay footage with visible UI elements and minimap.
    """)

def generate_text_summary(results):
    """Generate a text summary of the analysis"""
    summary = f"""
MOBILE LEGENDS BANG BANG - VIDEO ANALYSIS REPORT
===============================================

Video: {results['video_info']['filename']}
Duration: {results['video_info']['duration']:.1f} seconds
Analysis Date: {results['video_info']['analysis_timestamp']}

EXECUTIVE SUMMARY
-----------------
• Total Events Detected: {results['summary']['total_events']}
• Tactical Insights Generated: {results['summary']['total_insights']}
• Average Risk Level: {results['summary']['average_risk_level']:.2f}
• Dominant Formation: {results['summary']['dominant_formation']}

KEY VULNERABILITIES
-------------------
"""
    
    for i, vuln in enumerate(results['summary']['key_vulnerabilities'], 1):
        summary += f"{i}. {vuln}\n"
    
    summary += "\nRECOMMENDATIONS\n"
    summary += "---------------\n"
    
    for i, rec in enumerate(results['recommendations'], 1):
        summary += f"{i}. {rec}\n"
    
    return summary

if __name__ == "__main__":
    main()
