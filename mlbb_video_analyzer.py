"""
Mobile Legends Bang Bang Video Analysis System
Provides tactical analysis similar to football analytics for MLBB highlights
"""

import cv2
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import json
import matplotlib.pyplot as plt
import seaborn as sns
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple, Optional
import os
from pathlib import Path

@dataclass
class GameEvent:
    """Represents a game event detected in the video"""
    timestamp: float
    event_type: str
    description: str
    coordinates: Tuple[int, int]
    confidence: float
    heroes_involved: List[str]
    impact_score: float

@dataclass
class TeamPosition:
    """Represents team positioning at a specific moment"""
    timestamp: float
    team: str
    formation: str
    map_control: Dict[str, float]
    objective_focus: str
    risk_level: float

@dataclass
class TacticalInsight:
    """Represents a tactical insight or vulnerability"""
    timestamp: float
    insight_type: str
    description: str
    severity: str
    recommendation: str
    affected_heroes: List[str]

class MLBBVideoAnalyzer:
    def __init__(self, hero_data_path: str = None):
        """Initialize the video analyzer with hero statistics"""
        self.events = []
        self.team_positions = []
        self.tactical_insights = []
        
        # Load hero data if available
        if hero_data_path and os.path.exists(hero_data_path):
            self.hero_stats = pd.read_csv(hero_data_path)
        else:
            self.hero_stats = None
            
        # Initialize detection models (placeholder for actual CV models)
        self.setup_detection_models()
        
        # Game knowledge base
        self.setup_game_knowledge()
    
    def setup_detection_models(self):
        """Setup computer vision models for object detection"""
        # In a real implementation, you would load pre-trained models here
        # For now, we'll simulate detection capabilities
        self.models = {
            'hero_detection': None,  # Would be a YOLO or similar model
            'minimap_analysis': None,
            'ui_element_detection': None,
            'skill_detection': None
        }
    
    def setup_game_knowledge(self):
        """Setup game knowledge base for tactical analysis"""
        self.game_knowledge = {
            'objectives': {
                'turtle': {'importance': 0.7, 'timing': [4, 8, 12], 'gold_value': 1000},
                'lord': {'importance': 0.9, 'timing': [8, 15, 20], 'gold_value': 2000},
                'towers': {'importance': 0.8, 'gold_value': 500},
                'inhibitors': {'importance': 0.85, 'gold_value': 100}
            },
            'formations': {
                'split_push': {'description': '4-1 formation with one hero pushing side lane'},
                'teamfight': {'description': '5v5 grouped formation'},
                'pick_off': {'description': 'Scattered formation looking for isolated targets'},
                'turtle_control': {'description': 'Formation focused on turtle area'},
                'lord_attempt': {'description': 'Formation attempting lord'}
            },
            'vulnerabilities': {
                'overextension': {'severity': 'high', 'description': 'Heroes too far from team'},
                'poor_positioning': {'severity': 'medium', 'description': 'Suboptimal hero positioning'},
                'missed_timing': {'severity': 'high', 'description': 'Wrong timing for objectives'},
                'draft_weakness': {'severity': 'medium', 'description': 'Team composition weakness'},
                'itemization_error': {'severity': 'low', 'description': 'Suboptimal item choices'}
            }
        }
    
    def analyze_video(self, video_path: str, output_dir: str = None) -> Dict:
        """Main method to analyze a MLBB highlight video"""
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video file not found: {video_path}")
        
        if output_dir is None:
            output_dir = os.path.dirname(video_path)
        
        print(f"🎮 Starting MLBB Video Analysis for: {os.path.basename(video_path)}")
        
        # Extract video information
        video_info = self.extract_video_info(video_path)
        
        # Process video frames
        events = self.process_video_frames(video_path)
        
        # Analyze team positioning
        positioning_analysis = self.analyze_team_positioning(events)
        
        # Identify tactical insights and vulnerabilities
        tactical_analysis = self.identify_tactical_insights(events, positioning_analysis)
        
        # Generate comprehensive report
        analysis_report = self.generate_analysis_report(
            video_info, events, positioning_analysis, tactical_analysis
        )
        
        # Save results
        self.save_analysis_results(analysis_report, output_dir, video_path)
        
        return analysis_report
    
    def extract_video_info(self, video_path: str) -> Dict:
        """Extract basic video information"""
        cap = cv2.VideoCapture(video_path)
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = frame_count / fps if fps > 0 else 0
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        cap.release()
        
        return {
            'filename': os.path.basename(video_path),
            'duration': duration,
            'fps': fps,
            'frame_count': frame_count,
            'resolution': f"{width}x{height}",
            'analysis_timestamp': datetime.now().isoformat()
        }
    
    def process_video_frames(self, video_path: str) -> List[GameEvent]:
        """Process video frames to detect game events"""
        cap = cv2.VideoCapture(video_path)
        events = []
        
        frame_count = 0
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        print("📹 Processing video frames...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            timestamp = frame_count / fps
            
            # Simulate event detection (in real implementation, use CV models)
            detected_events = self.simulate_event_detection(frame, timestamp)
            events.extend(detected_events)
            
            frame_count += 1
            
            # Progress indicator
            if frame_count % int(fps * 5) == 0:  # Every 5 seconds
                print(f"⏱️  Processed {timestamp:.1f}s of video...")
        
        cap.release()
        print(f"✅ Processed {len(events)} events from {frame_count} frames")
        
        return events
    
    def simulate_event_detection(self, frame: np.ndarray, timestamp: float) -> List[GameEvent]:
        """Simulate event detection (replace with actual CV detection)"""
        events = []
        
        # Simulate various game events based on timestamp
        if timestamp % 30 < 1:  # Every 30 seconds, simulate a teamfight
            events.append(GameEvent(
                timestamp=timestamp,
                event_type="teamfight",
                description="5v5 teamfight initiated",
                coordinates=(640, 360),
                confidence=0.85,
                heroes_involved=["Gusion", "Aamon", "Lolita", "Gloo", "Silvanna"],
                impact_score=0.9
            ))
        
        if timestamp % 45 < 1:  # Objective attempt
            events.append(GameEvent(
                timestamp=timestamp,
                event_type="objective",
                description="Turtle attempt by blue team",
                coordinates=(400, 500),
                confidence=0.78,
                heroes_involved=["Gusion", "Aamon", "Lolita"],
                impact_score=0.7
            ))
        
        if timestamp % 20 < 1:  # Gank attempt
            events.append(GameEvent(
                timestamp=timestamp,
                event_type="gank",
                description="3v1 gank in top lane",
                coordinates=(200, 200),
                confidence=0.72,
                heroes_involved=["Gloo", "Silvanna", "Odette"],
                impact_score=0.6
            ))
        
        return events
    
    def analyze_team_positioning(self, events: List[GameEvent]) -> List[TeamPosition]:
        """Analyze team positioning and formations"""
        positions = []
        
        print("🎯 Analyzing team positioning...")
        
        for i, event in enumerate(events):
            if event.event_type in ["teamfight", "objective", "gank"]:
                # Analyze formation based on event
                formation = self.determine_formation(event)
                map_control = self.calculate_map_control(event)
                
                position = TeamPosition(
                    timestamp=event.timestamp,
                    team="blue" if i % 2 == 0 else "red",
                    formation=formation,
                    map_control=map_control,
                    objective_focus=self.determine_objective_focus(event),
                    risk_level=self.calculate_risk_level(event)
                )
                positions.append(position)
        
        return positions
    
    def determine_formation(self, event: GameEvent) -> str:
        """Determine team formation based on event"""
        if event.event_type == "teamfight":
            return "teamfight"
        elif event.event_type == "objective":
            return "turtle_control" if "turtle" in event.description else "lord_attempt"
        elif event.event_type == "gank":
            return "pick_off"
        else:
            return "split_push"
    
    def calculate_map_control(self, event: GameEvent) -> Dict[str, float]:
        """Calculate map control percentages"""
        # Simulate map control calculation
        return {
            "top_lane": np.random.uniform(0.3, 0.8),
            "mid_lane": np.random.uniform(0.4, 0.7),
            "bot_lane": np.random.uniform(0.2, 0.9),
            "jungle": np.random.uniform(0.3, 0.8),
            "river": np.random.uniform(0.1, 0.6)
        }
    
    def determine_objective_focus(self, event: GameEvent) -> str:
        """Determine what objective the team is focusing on"""
        if "turtle" in event.description.lower():
            return "turtle"
        elif "lord" in event.description.lower():
            return "lord"
        elif "tower" in event.description.lower():
            return "tower"
        else:
            return "teamfight"
    
    def calculate_risk_level(self, event: GameEvent) -> float:
        """Calculate risk level of current positioning"""
        base_risk = 0.5
        
        if event.event_type == "teamfight":
            base_risk += 0.3
        elif event.event_type == "gank":
            base_risk += 0.2
        elif event.event_type == "objective":
            base_risk += 0.1
        
        return min(base_risk + np.random.uniform(-0.2, 0.2), 1.0)
    
    def identify_tactical_insights(self, events: List[GameEvent], 
                                 positions: List[TeamPosition]) -> List[TacticalInsight]:
        """Identify tactical insights and vulnerabilities"""
        insights = []
        
        print("🧠 Identifying tactical insights...")
        
        for i, event in enumerate(events):
            # Analyze for various tactical insights
            insights.extend(self.check_positioning_vulnerabilities(event, positions))
            insights.extend(self.check_timing_issues(event, events))
            insights.extend(self.check_draft_synergies(event))
            insights.extend(self.check_itemization_efficiency(event))
        
        return insights
    
    def check_positioning_vulnerabilities(self, event: GameEvent, 
                                        positions: List[TeamPosition]) -> List[TacticalInsight]:
        """Check for positioning vulnerabilities"""
        insights = []
        
        if event.event_type == "gank" and len(event.heroes_involved) == 1:
            insights.append(TacticalInsight(
                timestamp=event.timestamp,
                insight_type="vulnerability",
                description="Hero isolated and vulnerable to gank",
                severity="high",
                recommendation="Stay closer to team or ward better",
                affected_heroes=event.heroes_involved
            ))
        
        return insights
    
    def check_timing_issues(self, event: GameEvent, all_events: List[GameEvent]) -> List[TacticalInsight]:
        """Check for timing-related issues"""
        insights = []
        
        if event.event_type == "objective":
            # Check if objective timing is optimal
            game_time = event.timestamp
            if "turtle" in event.description and game_time < 240:  # Before 4 minutes
                insights.append(TacticalInsight(
                    timestamp=event.timestamp,
                    insight_type="timing",
                    description="Early turtle attempt - risky timing",
                    severity="medium",
                    recommendation="Wait for better timing or ensure team advantage",
                    affected_heroes=event.heroes_involved
                ))
        
        return insights
    
    def check_draft_synergies(self, event: GameEvent) -> List[TacticalInsight]:
        """Check draft composition synergies"""
        insights = []
        
        # Example: Check if Aamon and Gusion are both in team (assassin heavy)
        if "Aamon" in event.heroes_involved and "Gusion" in event.heroes_involved:
            insights.append(TacticalInsight(
                timestamp=event.timestamp,
                insight_type="draft",
                description="Double assassin composition - high burst potential but vulnerable to CC",
                severity="medium",
                recommendation="Focus on quick eliminations and avoid prolonged fights",
                affected_heroes=["Aamon", "Gusion"]
            ))
        
        return insights
    
    def check_itemization_efficiency(self, event: GameEvent) -> List[TacticalInsight]:
        """Check itemization efficiency"""
        insights = []
        
        # Simulate itemization analysis
        if event.event_type == "teamfight" and event.impact_score < 0.5:
            insights.append(TacticalInsight(
                timestamp=event.timestamp,
                insight_type="itemization",
                description="Low teamfight impact - consider defensive items",
                severity="low",
                recommendation="Build more survivability items for better teamfight presence",
                affected_heroes=event.heroes_involved
            ))
        
        return insights
    
    def generate_analysis_report(self, video_info: Dict, events: List[GameEvent],
                               positions: List[TeamPosition], 
                               insights: List[TacticalInsight]) -> Dict:
        """Generate comprehensive analysis report"""
        
        print("📊 Generating analysis report...")
        
        # Calculate statistics
        event_stats = self.calculate_event_statistics(events)
        positioning_stats = self.calculate_positioning_statistics(positions)
        vulnerability_analysis = self.analyze_vulnerabilities(insights)
        
        report = {
            'video_info': video_info,
            'summary': {
                'total_events': len(events),
                'total_insights': len(insights),
                'average_risk_level': np.mean([p.risk_level for p in positions]) if positions else 0,
                'dominant_formation': self.get_dominant_formation(positions),
                'key_vulnerabilities': self.get_top_vulnerabilities(insights, 3)
            },
            'event_analysis': event_stats,
            'positioning_analysis': positioning_stats,
            'tactical_insights': vulnerability_analysis,
            'recommendations': self.generate_recommendations(insights),
            'detailed_events': [asdict(event) for event in events],
            'detailed_positions': [asdict(pos) for pos in positions],
            'detailed_insights': [asdict(insight) for insight in insights]
        }
        
        return report
    
    def calculate_event_statistics(self, events: List[GameEvent]) -> Dict:
        """Calculate event-based statistics"""
        if not events:
            return {}
        
        event_types = [e.event_type for e in events]
        event_counts = pd.Series(event_types).value_counts().to_dict()
        
        avg_impact = np.mean([e.impact_score for e in events])
        avg_confidence = np.mean([e.confidence for e in events])
        
        return {
            'event_distribution': event_counts,
            'average_impact_score': round(avg_impact, 3),
            'average_confidence': round(avg_confidence, 3),
            'total_duration': max([e.timestamp for e in events]) if events else 0
        }
    
    def calculate_positioning_statistics(self, positions: List[TeamPosition]) -> Dict:
        """Calculate positioning-based statistics"""
        if not positions:
            return {}
        
        formations = [p.formation for p in positions]
        formation_counts = pd.Series(formations).value_counts().to_dict()
        
        avg_risk = np.mean([p.risk_level for p in positions])
        
        # Calculate average map control
        map_control_avg = {}
        if positions:
            for area in positions[0].map_control.keys():
                map_control_avg[area] = np.mean([p.map_control[area] for p in positions])
        
        return {
            'formation_distribution': formation_counts,
            'average_risk_level': round(avg_risk, 3),
            'map_control_average': {k: round(v, 3) for k, v in map_control_avg.items()}
        }
    
    def analyze_vulnerabilities(self, insights: List[TacticalInsight]) -> Dict:
        """Analyze vulnerabilities and tactical insights"""
        if not insights:
            return {}
        
        insight_types = [i.insight_type for i in insights]
        type_counts = pd.Series(insight_types).value_counts().to_dict()
        
        severities = [i.severity for i in insights]
        severity_counts = pd.Series(severities).value_counts().to_dict()
        
        return {
            'insight_type_distribution': type_counts,
            'severity_distribution': severity_counts,
            'total_vulnerabilities': len([i for i in insights if i.insight_type == 'vulnerability']),
            'critical_issues': len([i for i in insights if i.severity == 'high'])
        }
    
    def get_dominant_formation(self, positions: List[TeamPosition]) -> str:
        """Get the most commonly used formation"""
        if not positions:
            return "unknown"
        
        formations = [p.formation for p in positions]
        return pd.Series(formations).mode().iloc[0] if formations else "unknown"
    
    def get_top_vulnerabilities(self, insights: List[TacticalInsight], top_n: int = 3) -> List[str]:
        """Get top vulnerabilities by severity and frequency"""
        vulnerabilities = [i for i in insights if i.insight_type == 'vulnerability']
        
        # Sort by severity (high > medium > low) and frequency
        severity_order = {'high': 3, 'medium': 2, 'low': 1}
        vulnerabilities.sort(key=lambda x: severity_order.get(x.severity, 0), reverse=True)
        
        return [v.description for v in vulnerabilities[:top_n]]
    
    def generate_recommendations(self, insights: List[TacticalInsight]) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        # Group insights by type and generate recommendations
        high_severity = [i for i in insights if i.severity == 'high']
        if high_severity:
            recommendations.append("🔴 Address high-severity positioning and timing issues immediately")
        
        vulnerability_count = len([i for i in insights if i.insight_type == 'vulnerability'])
        if vulnerability_count > 3:
            recommendations.append("🛡️ Focus on defensive positioning and vision control")
        
        draft_issues = [i for i in insights if i.insight_type == 'draft']
        if draft_issues:
            recommendations.append("📋 Review team composition for better synergy")
        
        timing_issues = [i for i in insights if i.insight_type == 'timing']
        if timing_issues:
            recommendations.append("⏰ Improve objective timing and macro decision making")
        
        return recommendations
    
    def save_analysis_results(self, report: Dict, output_dir: str, video_path: str):
        """Save analysis results to files"""
        video_name = Path(video_path).stem
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save JSON report
        json_path = os.path.join(output_dir, f"{video_name}_analysis_{timestamp}.json")
        with open(json_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        # Generate and save visualizations
        self.create_visualizations(report, output_dir, video_name, timestamp)
        
        # Generate text summary
        self.create_text_summary(report, output_dir, video_name, timestamp)
        
        print(f"📁 Analysis results saved to: {output_dir}")
        print(f"📄 JSON Report: {json_path}")
    
    def create_visualizations(self, report: Dict, output_dir: str, video_name: str, timestamp: str):
        """Create visualization charts"""
        plt.style.use('dark_background')
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle(f'MLBB Video Analysis: {video_name}', fontsize=16, color='white')
        
        # Event Distribution
        if report['event_analysis'].get('event_distribution'):
            event_data = report['event_analysis']['event_distribution']
            axes[0, 0].pie(event_data.values(), labels=event_data.keys(), autopct='%1.1f%%')
            axes[0, 0].set_title('Event Distribution', color='white')
        
        # Formation Usage
        if report['positioning_analysis'].get('formation_distribution'):
            formation_data = report['positioning_analysis']['formation_distribution']
            axes[0, 1].bar(formation_data.keys(), formation_data.values(), color='skyblue')
            axes[0, 1].set_title('Formation Usage', color='white')
            axes[0, 1].tick_params(colors='white')
        
        # Vulnerability Severity
        if report['tactical_insights'].get('severity_distribution'):
            severity_data = report['tactical_insights']['severity_distribution']
            colors = {'high': 'red', 'medium': 'orange', 'low': 'yellow'}
            bar_colors = [colors.get(k, 'gray') for k in severity_data.keys()]
            axes[1, 0].bar(severity_data.keys(), severity_data.values(), color=bar_colors)
            axes[1, 0].set_title('Vulnerability Severity', color='white')
            axes[1, 0].tick_params(colors='white')
        
        # Map Control (if available)
        if report['positioning_analysis'].get('map_control_average'):
            map_data = report['positioning_analysis']['map_control_average']
            axes[1, 1].bar(map_data.keys(), map_data.values(), color='lightgreen')
            axes[1, 1].set_title('Average Map Control', color='white')
            axes[1, 1].tick_params(colors='white')
            axes[1, 1].set_ylim(0, 1)
        
        plt.tight_layout()
        chart_path = os.path.join(output_dir, f"{video_name}_charts_{timestamp}.png")
        plt.savefig(chart_path, facecolor='black', dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"📊 Visualization saved: {chart_path}")
    
    def create_text_summary(self, report: Dict, output_dir: str, video_name: str, timestamp: str):
        """Create a readable text summary"""
        summary_path = os.path.join(output_dir, f"{video_name}_summary_{timestamp}.txt")
        
        with open(summary_path, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write(f"MOBILE LEGENDS BANG BANG - VIDEO ANALYSIS REPORT\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Video: {report['video_info']['filename']}\n")
            f.write(f"Duration: {report['video_info']['duration']:.1f} seconds\n")
            f.write(f"Analysis Date: {report['video_info']['analysis_timestamp']}\n\n")
            
            f.write("EXECUTIVE SUMMARY\n")
            f.write("-" * 20 + "\n")
            f.write(f"• Total Events Detected: {report['summary']['total_events']}\n")
            f.write(f"• Tactical Insights Generated: {report['summary']['total_insights']}\n")
            f.write(f"• Average Risk Level: {report['summary']['average_risk_level']:.2f}\n")
            f.write(f"• Dominant Formation: {report['summary']['dominant_formation']}\n\n")
            
            f.write("KEY VULNERABILITIES\n")
            f.write("-" * 20 + "\n")
            for i, vuln in enumerate(report['summary']['key_vulnerabilities'], 1):
                f.write(f"{i}. {vuln}\n")
            f.write("\n")
            
            f.write("RECOMMENDATIONS\n")
            f.write("-" * 20 + "\n")
            for i, rec in enumerate(report['recommendations'], 1):
                f.write(f"{i}. {rec}\n")
            f.write("\n")
            
            f.write("DETAILED STATISTICS\n")
            f.write("-" * 20 + "\n")
            f.write(f"Average Impact Score: {report['event_analysis'].get('average_impact_score', 'N/A')}\n")
            f.write(f"Detection Confidence: {report['event_analysis'].get('average_confidence', 'N/A')}\n")
            f.write(f"Critical Issues: {report['tactical_insights'].get('critical_issues', 0)}\n")
        
        print(f"📄 Text summary saved: {summary_path}")

def main():
    """Main function for command-line usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='MLBB Video Analysis Tool')
    parser.add_argument('video_path', help='Path to the MLBB highlight video')
    parser.add_argument('--hero-data', help='Path to hero statistics CSV file')
    parser.add_argument('--output-dir', help='Output directory for results')
    
    args = parser.parse_args()
    
    # Initialize analyzer
    analyzer = MLBBVideoAnalyzer(hero_data_path=args.hero_data)
    
    # Analyze video
    try:
        results = analyzer.analyze_video(args.video_path, args.output_dir)
        print("\n🎉 Analysis completed successfully!")
        print(f"📊 Generated {results['summary']['total_insights']} tactical insights")
        print(f"🎯 Detected {results['summary']['total_events']} game events")
        
    except Exception as e:
        print(f"❌ Analysis failed: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
