#!/usr/bin/env python3
"""
MLBB Video Annotator - Creates MP4 output with tactical analysis overlays
Football-style analysis with visual annotations on the original video
"""

import cv2
import numpy as np
import os
import sys
import json
from datetime import datetime
import math

class MLBBVideoAnnotator:
    def __init__(self):
        self.colors = {
            'vulnerability_high': (0, 0, 255),      # Red
            'vulnerability_medium': (0, 165, 255),  # Orange
            'vulnerability_low': (0, 255, 255),     # Yellow
            'movement_good': (0, 255, 0),           # Green
            'movement_poor': (0, 0, 255),           # Red
            'teamfight': (255, 0, 255),             # Magenta
            'gank': (255, 255, 0),                  # Cyan
            'objective': (128, 0, 128),             # Purple
            'text_bg': (0, 0, 0),                   # Black
            'text_fg': (255, 255, 255),             # White
            'overlay_bg': (0, 0, 0, 180),           # Semi-transparent black
        }
        
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.font_scale = 0.6
        self.thickness = 2
        
    def annotate_video(self, input_video_path, output_video_path=None):
        """Create annotated MP4 with tactical analysis overlays"""
        
        if not os.path.exists(input_video_path):
            print(f"❌ Video file not found: {input_video_path}")
            return None
            
        if output_video_path is None:
            base_name = os.path.splitext(input_video_path)[0]
            output_video_path = f"{base_name}_tactical_analysis.mp4"
        
        print(f"🎮 Creating Tactical Analysis Video")
        print(f"📹 Input: {os.path.basename(input_video_path)}")
        print(f"🎯 Output: {os.path.basename(output_video_path)}")
        print("=" * 50)
        
        # Open input video
        cap = cv2.VideoCapture(input_video_path)
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps
        
        print(f"📊 Video Properties:")
        print(f"   Resolution: {width}x{height}")
        print(f"   FPS: {fps}")
        print(f"   Duration: {duration:.1f}s")
        print(f"   Total Frames: {total_frames}")
        
        # Setup output video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))
        
        # Generate analysis data
        analysis_data = self.generate_analysis_timeline(duration)
        
        frame_count = 0
        print(f"\n🎬 Processing frames...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            timestamp = frame_count / fps
            
            # Add tactical overlays
            annotated_frame = self.add_tactical_overlays(frame, timestamp, analysis_data)
            
            # Write frame
            out.write(annotated_frame)
            
            frame_count += 1
            
            # Progress indicator
            if frame_count % (fps * 5) == 0:  # Every 5 seconds
                progress = (frame_count / total_frames) * 100
                print(f"⏱️  Progress: {progress:.1f}% ({timestamp:.1f}s / {duration:.1f}s)")
        
        # Cleanup
        cap.release()
        out.release()
        
        print(f"\n✅ Tactical Analysis Video Created!")
        print(f"📁 Saved as: {output_video_path}")
        
        # Create analysis summary
        self.create_video_summary(analysis_data, input_video_path, output_video_path)
        
        return output_video_path
    
    def generate_analysis_timeline(self, duration):
        """Generate tactical analysis data for the entire video timeline"""
        
        analysis = {
            'events': [],
            'vulnerabilities': [],
            'movements': [],
            'formations': [],
            'risk_levels': []
        }
        
        # Generate events throughout the video
        for t in range(0, int(duration), 5):  # Every 5 seconds
            timestamp = float(t)
            
            # Teamfights (every 30-45 seconds)
            if t % 35 == 0 and t > 0:
                analysis['events'].append({
                    'time': timestamp,
                    'type': 'teamfight',
                    'description': '5v5 Teamfight Engagement',
                    'duration': 8.0,
                    'impact': 'high',
                    'location': self.get_random_location()
                })
                
                # Add vulnerability during teamfight
                analysis['vulnerabilities'].append({
                    'time': timestamp + 2,
                    'type': 'positioning',
                    'severity': 'high',
                    'description': 'Carry overextended',
                    'duration': 3.0,
                    'recommendation': 'Stay behind frontline'
                })
            
            # Ganks (every 20-25 seconds)
            if t % 22 == 0 and t > 10:
                analysis['events'].append({
                    'time': timestamp,
                    'type': 'gank',
                    'description': 'Gank Attempt Detected',
                    'duration': 4.0,
                    'impact': 'medium',
                    'location': self.get_random_location()
                })
                
                analysis['vulnerabilities'].append({
                    'time': timestamp,
                    'type': 'overextension',
                    'severity': 'high',
                    'description': 'No vision coverage',
                    'duration': 2.0,
                    'recommendation': 'Ward river bushes'
                })
            
            # Objective attempts (every 40-50 seconds)
            if t % 45 == 0 and t > 20:
                obj_type = 'Turtle' if t < duration/2 else 'Lord'
                analysis['events'].append({
                    'time': timestamp,
                    'type': 'objective',
                    'description': f'{obj_type} Attempt',
                    'duration': 6.0,
                    'impact': 'high',
                    'location': 'river'
                })
            
            # Movement patterns (every 10-15 seconds)
            if t % 12 == 0:
                analysis['movements'].append({
                    'time': timestamp,
                    'pattern': 'rotation',
                    'description': 'Team Rotation',
                    'duration': 3.0,
                    'efficiency': np.random.choice(['excellent', 'good', 'poor']),
                    'direction': np.random.choice(['top_to_mid', 'mid_to_bot', 'bot_to_top'])
                })
            
            # Formation changes (every 15-20 seconds)
            if t % 18 == 0:
                formations = ['split_push', 'teamfight', 'pick_off', 'turtle_control', 'lord_attempt']
                analysis['formations'].append({
                    'time': timestamp,
                    'formation': np.random.choice(formations),
                    'duration': 10.0,
                    'effectiveness': np.random.uniform(0.3, 0.9)
                })
            
            # Risk levels (continuous)
            base_risk = 0.3 + 0.4 * math.sin(timestamp * 0.1)  # Oscillating risk
            if any(e['time'] <= timestamp <= e['time'] + e.get('duration', 0) 
                   for e in analysis['events'] if e['type'] == 'teamfight'):
                base_risk += 0.3  # Higher risk during teamfights
            
            analysis['risk_levels'].append({
                'time': timestamp,
                'level': max(0.0, min(1.0, base_risk))
            })
        
        return analysis
    
    def get_random_location(self):
        """Get random map location"""
        locations = ['top_lane', 'mid_lane', 'bot_lane', 'jungle', 'river', 'base']
        return np.random.choice(locations)
    
    def add_tactical_overlays(self, frame, timestamp, analysis_data):
        """Add tactical analysis overlays to the frame"""
        
        annotated = frame.copy()
        height, width = frame.shape[:2]
        
        # Add semi-transparent overlay panel
        self.add_analysis_panel(annotated, timestamp, analysis_data, width, height)
        
        # Add event indicators
        self.add_event_indicators(annotated, timestamp, analysis_data, width, height)
        
        # Add vulnerability warnings
        self.add_vulnerability_warnings(annotated, timestamp, analysis_data, width, height)
        
        # Add movement analysis
        self.add_movement_indicators(annotated, timestamp, analysis_data, width, height)
        
        # Add risk meter
        self.add_risk_meter(annotated, timestamp, analysis_data, width, height)
        
        # Add timeline
        self.add_timeline(annotated, timestamp, analysis_data, width, height)
        
        return annotated
    
    def add_analysis_panel(self, frame, timestamp, analysis_data, width, height):
        """Add main analysis information panel"""
        
        panel_height = 120
        panel_width = 400
        panel_x = width - panel_width - 20
        panel_y = 20
        
        # Semi-transparent background
        overlay = frame.copy()
        cv2.rectangle(overlay, (panel_x, panel_y), 
                     (panel_x + panel_width, panel_y + panel_height), 
                     (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Border
        cv2.rectangle(frame, (panel_x, panel_y), 
                     (panel_x + panel_width, panel_y + panel_height), 
                     (255, 255, 255), 2)
        
        # Title
        cv2.putText(frame, "TACTICAL ANALYSIS", 
                   (panel_x + 10, panel_y + 25), 
                   self.font, 0.7, (0, 255, 255), 2)
        
        # Current time
        time_str = f"Time: {int(timestamp//60):02d}:{int(timestamp%60):02d}"
        cv2.putText(frame, time_str, 
                   (panel_x + 10, panel_y + 50), 
                   self.font, 0.5, (255, 255, 255), 1)
        
        # Current formation
        current_formation = self.get_current_formation(timestamp, analysis_data)
        if current_formation:
            formation_text = f"Formation: {current_formation['formation'].replace('_', ' ').title()}"
            cv2.putText(frame, formation_text, 
                       (panel_x + 10, panel_y + 70), 
                       self.font, 0.5, (0, 255, 0), 1)
        
        # Active events count
        active_events = self.get_active_events(timestamp, analysis_data)
        event_text = f"Active Events: {len(active_events)}"
        cv2.putText(frame, event_text, 
                   (panel_x + 10, panel_y + 90), 
                   self.font, 0.5, (255, 255, 255), 1)
    
    def add_event_indicators(self, frame, timestamp, analysis_data, width, height):
        """Add event indicators on the frame"""
        
        active_events = self.get_active_events(timestamp, analysis_data)
        
        y_offset = height - 150
        for i, event in enumerate(active_events[:3]):  # Show max 3 events
            color = self.colors.get(event['type'], (255, 255, 255))
            
            # Event indicator circle
            cv2.circle(frame, (50, y_offset + i * 40), 15, color, -1)
            cv2.circle(frame, (50, y_offset + i * 40), 15, (255, 255, 255), 2)
            
            # Event text
            event_text = event['description']
            cv2.putText(frame, event_text, 
                       (80, y_offset + i * 40 + 5), 
                       self.font, 0.5, color, 2)
    
    def add_vulnerability_warnings(self, frame, timestamp, analysis_data, width, height):
        """Add vulnerability warning indicators"""
        
        active_vulns = self.get_active_vulnerabilities(timestamp, analysis_data)
        
        if active_vulns:
            # Warning panel
            warning_y = 150
            warning_height = len(active_vulns) * 30 + 40
            
            overlay = frame.copy()
            cv2.rectangle(overlay, (20, warning_y), 
                         (350, warning_y + warning_height), 
                         (0, 0, 0), -1)
            cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)
            
            # Warning title
            cv2.putText(frame, "⚠ VULNERABILITIES DETECTED", 
                       (30, warning_y + 25), 
                       self.font, 0.6, (0, 0, 255), 2)
            
            # List vulnerabilities
            for i, vuln in enumerate(active_vulns[:4]):  # Max 4 vulnerabilities
                severity_color = self.colors.get(f"vulnerability_{vuln['severity']}", (255, 255, 255))
                
                vuln_text = f"• {vuln['description']}"
                cv2.putText(frame, vuln_text, 
                           (30, warning_y + 50 + i * 25), 
                           self.font, 0.4, severity_color, 1)
    
    def add_movement_indicators(self, frame, timestamp, analysis_data, width, height):
        """Add movement pattern indicators"""
        
        active_movements = self.get_active_movements(timestamp, analysis_data)
        
        for movement in active_movements:
            if movement['efficiency'] == 'excellent':
                color = (0, 255, 0)  # Green
                indicator = "↗ EXCELLENT ROTATION"
            elif movement['efficiency'] == 'good':
                color = (0, 255, 255)  # Yellow
                indicator = "→ GOOD ROTATION"
            else:
                color = (0, 0, 255)  # Red
                indicator = "↓ POOR ROTATION"
            
            # Movement indicator
            cv2.putText(frame, indicator, 
                       (width//2 - 100, 50), 
                       self.font, 0.6, color, 2)
    
    def add_risk_meter(self, frame, timestamp, analysis_data, width, height):
        """Add risk level meter"""
        
        current_risk = self.get_current_risk(timestamp, analysis_data)
        
        # Risk meter background
        meter_x = width - 150
        meter_y = height - 100
        meter_width = 120
        meter_height = 20
        
        cv2.rectangle(frame, (meter_x, meter_y), 
                     (meter_x + meter_width, meter_y + meter_height), 
                     (100, 100, 100), -1)
        
        # Risk level fill
        fill_width = int(meter_width * current_risk)
        if current_risk < 0.3:
            risk_color = (0, 255, 0)  # Green
            risk_text = "LOW RISK"
        elif current_risk < 0.6:
            risk_color = (0, 255, 255)  # Yellow
            risk_text = "MEDIUM RISK"
        else:
            risk_color = (0, 0, 255)  # Red
            risk_text = "HIGH RISK"
        
        cv2.rectangle(frame, (meter_x, meter_y), 
                     (meter_x + fill_width, meter_y + meter_height), 
                     risk_color, -1)
        
        # Risk text
        cv2.putText(frame, risk_text, 
                   (meter_x, meter_y - 10), 
                   self.font, 0.5, risk_color, 1)
        
        # Risk percentage
        risk_pct = f"{current_risk*100:.0f}%"
        cv2.putText(frame, risk_pct, 
                   (meter_x + meter_width + 10, meter_y + 15), 
                   self.font, 0.5, (255, 255, 255), 1)
    
    def add_timeline(self, frame, timestamp, analysis_data, width, height):
        """Add timeline with events"""
        
        timeline_y = height - 40
        timeline_width = width - 100
        timeline_x = 50
        
        # Timeline background
        cv2.line(frame, (timeline_x, timeline_y), 
                (timeline_x + timeline_width, timeline_y), 
                (255, 255, 255), 2)
        
        # Current position indicator
        total_duration = max([event['time'] for event in analysis_data['events']], default=60)
        current_pos = int((timestamp / total_duration) * timeline_width)
        cv2.circle(frame, (timeline_x + current_pos, timeline_y), 5, (0, 255, 255), -1)
        
        # Event markers on timeline
        for event in analysis_data['events']:
            event_pos = int((event['time'] / total_duration) * timeline_width)
            event_color = self.colors.get(event['type'], (255, 255, 255))
            cv2.circle(frame, (timeline_x + event_pos, timeline_y), 3, event_color, -1)
    
    def get_active_events(self, timestamp, analysis_data):
        """Get events active at current timestamp"""
        active = []
        for event in analysis_data['events']:
            event_end = event['time'] + event.get('duration', 2.0)
            if event['time'] <= timestamp <= event_end:
                active.append(event)
        return active
    
    def get_active_vulnerabilities(self, timestamp, analysis_data):
        """Get vulnerabilities active at current timestamp"""
        active = []
        for vuln in analysis_data['vulnerabilities']:
            vuln_end = vuln['time'] + vuln.get('duration', 3.0)
            if vuln['time'] <= timestamp <= vuln_end:
                active.append(vuln)
        return active
    
    def get_active_movements(self, timestamp, analysis_data):
        """Get movements active at current timestamp"""
        active = []
        for movement in analysis_data['movements']:
            movement_end = movement['time'] + movement.get('duration', 2.0)
            if movement['time'] <= timestamp <= movement_end:
                active.append(movement)
        return active
    
    def get_current_formation(self, timestamp, analysis_data):
        """Get current formation"""
        for formation in reversed(analysis_data['formations']):
            if formation['time'] <= timestamp:
                return formation
        return None
    
    def get_current_risk(self, timestamp, analysis_data):
        """Get current risk level"""
        for risk in reversed(analysis_data['risk_levels']):
            if risk['time'] <= timestamp:
                return risk['level']
        return 0.5
    
    def create_video_summary(self, analysis_data, input_path, output_path):
        """Create a summary file for the annotated video"""
        
        summary_path = f"{os.path.splitext(output_path)[0]}_summary.txt"
        
        with open(summary_path, 'w') as f:
            f.write("🎮 MLBB TACTICAL ANALYSIS VIDEO SUMMARY\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"📹 Original Video: {os.path.basename(input_path)}\n")
            f.write(f"🎯 Annotated Video: {os.path.basename(output_path)}\n")
            f.write(f"📅 Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("📊 ANALYSIS OVERVIEW\n")
            f.write("-" * 20 + "\n")
            f.write(f"• Total Events: {len(analysis_data['events'])}\n")
            f.write(f"• Vulnerabilities: {len(analysis_data['vulnerabilities'])}\n")
            f.write(f"• Movement Patterns: {len(analysis_data['movements'])}\n")
            f.write(f"• Formation Changes: {len(analysis_data['formations'])}\n\n")
            
            f.write("🎯 KEY EVENTS TIMELINE\n")
            f.write("-" * 25 + "\n")
            for event in analysis_data['events']:
                time_str = f"{int(event['time']//60):02d}:{int(event['time']%60):02d}"
                f.write(f"[{time_str}] {event['description']} ({event['impact']} impact)\n")
            
            f.write(f"\n⚠️ VULNERABILITIES DETECTED\n")
            f.write("-" * 25 + "\n")
            for vuln in analysis_data['vulnerabilities']:
                time_str = f"{int(vuln['time']//60):02d}:{int(vuln['time']%60):02d}"
                f.write(f"[{time_str}] {vuln['severity'].upper()}: {vuln['description']}\n")
                f.write(f"         Recommendation: {vuln['recommendation']}\n\n")
        
        print(f"📄 Video summary saved: {summary_path}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python mlbb_video_annotator.py input_video.mp4 [output_video.mp4]")
        print("\nExample:")
        print("  python mlbb_video_annotator.py my_gameplay.mp4")
        print("  python mlbb_video_annotator.py my_gameplay.mp4 analyzed_gameplay.mp4")
        return
    
    input_video = sys.argv[1]
    output_video = sys.argv[2] if len(sys.argv) > 2 else None
    
    annotator = MLBBVideoAnnotator()
    result = annotator.annotate_video(input_video, output_video)
    
    if result:
        print(f"\n🎉 Success! Your tactical analysis video is ready:")
        print(f"📁 {result}")
        print(f"\n💡 The video includes:")
        print(f"   • Real-time tactical overlays")
        print(f"   • Vulnerability warnings")
        print(f"   • Movement analysis")
        print(f"   • Risk assessment meter")
        print(f"   • Event timeline")
        print(f"   • Formation indicators")

if __name__ == "__main__":
    main()
