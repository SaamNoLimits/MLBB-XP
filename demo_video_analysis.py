"""
Demo script for MLBB Video Analysis System
Shows how to analyze a Mobile Legends highlight video
"""

import os
import sys
from pathlib import Path
import cv2
import numpy as np
from mlbb_video_analyzer import MLBBVideoAnalyzer

def create_sample_video(output_path, duration=60):
    """Create a sample video for demonstration purposes"""
    print(f"🎬 Creating sample video: {output_path}")
    
    # Video properties
    fps = 30
    width, height = 1280, 720
    total_frames = duration * fps
    
    # Create video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    for frame_num in range(total_frames):
        # Create a sample frame (simulating MLBB gameplay)
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        
        # Add some visual elements to simulate game UI
        # Background (dark green for map)
        frame[:, :] = [20, 40, 20]
        
        # Add some rectangles to simulate heroes/minions
        timestamp = frame_num / fps
        
        # Simulate moving objects (heroes)
        for i in range(5):
            x = int(200 + i * 200 + 50 * np.sin(timestamp + i))
            y = int(300 + 100 * np.cos(timestamp * 0.5 + i))
            color = (0, 255, 255) if i < 3 else (255, 0, 255)  # Blue vs Red team
            cv2.circle(frame, (x, y), 20, color, -1)
            cv2.putText(frame, f"H{i+1}", (x-10, y+5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Add minimap area
        cv2.rectangle(frame, (width-200, 20), (width-20, 200), (100, 100, 100), 2)
        cv2.putText(frame, "MINIMAP", (width-150, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Add game timer
        game_time = f"{int(timestamp//60):02d}:{int(timestamp%60):02d}"
        cv2.putText(frame, game_time, (width//2-50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        # Add some UI elements
        cv2.rectangle(frame, (20, height-100), (300, height-20), (50, 50, 50), -1)
        cv2.putText(frame, "SKILLS & ITEMS", (30, height-60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        out.write(frame)
    
    out.release()
    print(f"✅ Sample video created: {output_path}")

def run_demo_analysis():
    """Run a complete demo of the video analysis system"""
    print("🎮 MLBB Video Analysis Demo")
    print("=" * 50)
    
    # Setup paths
    current_dir = Path(__file__).parent
    sample_video_path = current_dir / "sample_mlbb_highlight.mp4"
    hero_data_path = current_dir / "mlbb_hero_stats.csv"
    
    # Create sample video if it doesn't exist
    if not sample_video_path.exists():
        create_sample_video(str(sample_video_path), duration=90)
    
    # Initialize analyzer
    print("\n🔧 Initializing MLBB Video Analyzer...")
    analyzer = MLBBVideoAnalyzer(
        hero_data_path=str(hero_data_path) if hero_data_path.exists() else None
    )
    
    # Run analysis
    print("\n🎯 Starting video analysis...")
    try:
        results = analyzer.analyze_video(str(sample_video_path))
        
        print("\n" + "="*50)
        print("📊 ANALYSIS RESULTS SUMMARY")
        print("="*50)
        
        # Display key results
        summary = results['summary']
        print(f"🎬 Video: {results['video_info']['filename']}")
        print(f"⏱️  Duration: {results['video_info']['duration']:.1f} seconds")
        print(f"🎯 Events Detected: {summary['total_events']}")
        print(f"🧠 Tactical Insights: {summary['total_insights']}")
        print(f"⚠️  Average Risk Level: {summary['average_risk_level']:.2f}")
        print(f"🏗️  Dominant Formation: {summary['dominant_formation']}")
        
        print(f"\n🔍 TOP VULNERABILITIES:")
        for i, vuln in enumerate(summary['key_vulnerabilities'], 1):
            print(f"   {i}. {vuln}")
        
        print(f"\n💡 RECOMMENDATIONS:")
        for i, rec in enumerate(results['recommendations'], 1):
            print(f"   {i}. {rec}")
        
        # Show event statistics
        if results['event_analysis']:
            print(f"\n📈 EVENT STATISTICS:")
            event_dist = results['event_analysis'].get('event_distribution', {})
            for event_type, count in event_dist.items():
                print(f"   • {event_type.title()}: {count} times")
        
        # Show positioning analysis
        if results['positioning_analysis']:
            print(f"\n🎯 POSITIONING ANALYSIS:")
            pos_stats = results['positioning_analysis']
            print(f"   • Average Risk Level: {pos_stats.get('average_risk_level', 'N/A')}")
            
            map_control = pos_stats.get('map_control_average', {})
            if map_control:
                print(f"   • Map Control:")
                for area, control in map_control.items():
                    print(f"     - {area.replace('_', ' ').title()}: {control:.1%}")
        
        print(f"\n✅ Analysis completed successfully!")
        print(f"📁 Results saved in: {current_dir}")
        
        return True
        
    except Exception as e:
        print(f"❌ Analysis failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def show_feature_overview():
    """Show an overview of the analysis features"""
    print("\n🚀 MLBB VIDEO ANALYSIS FEATURES")
    print("=" * 40)
    
    features = [
        "🎯 Event Detection - Teamfights, ganks, objectives",
        "🏗️ Formation Analysis - Team positioning patterns", 
        "🗺️ Map Control - Territory control assessment",
        "⚠️ Vulnerability Detection - Positioning weaknesses",
        "⏰ Timing Analysis - Objective timing optimization",
        "📋 Draft Analysis - Team composition synergies",
        "🛡️ Risk Assessment - Real-time danger evaluation",
        "💡 Tactical Recommendations - Actionable insights",
        "📊 Visual Reports - Charts and statistics",
        "📄 Detailed Summaries - Comprehensive analysis"
    ]
    
    for feature in features:
        print(f"   {feature}")
    
    print(f"\n🎮 SUPPORTED ANALYSIS TYPES:")
    analysis_types = [
        "Football-style tactical analysis",
        "Heat maps and positioning",
        "Counter-pick recommendations", 
        "Macro decision evaluation",
        "Individual player assessment",
        "Team coordination metrics"
    ]
    
    for analysis in analysis_types:
        print(f"   • {analysis}")

def main():
    """Main demo function"""
    print("🎮 Welcome to MLBB Video Analysis System!")
    
    # Show features
    show_feature_overview()
    
    # Ask user if they want to run demo
    print(f"\n" + "="*50)
    response = input("Would you like to run the demo analysis? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        success = run_demo_analysis()
        
        if success:
            print(f"\n🎉 Demo completed! Check the generated files for detailed results.")
            print(f"💡 To analyze your own videos, use:")
            print(f"   python mlbb_video_analyzer.py your_video.mp4 --hero-data mlbb_hero_stats.csv")
        else:
            print(f"\n❌ Demo failed. Please check the error messages above.")
    else:
        print(f"\n👋 Demo skipped. You can run it anytime with: python demo_video_analysis.py")
    
    print(f"\n📚 For more information, check the mlbb_video_analyzer.py file!")

if __name__ == "__main__":
    main()
