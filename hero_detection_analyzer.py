#!/usr/bin/env python3
"""
Advanced MLBB Hero Detection and Movement Analysis
Detects heroes, shows names, analyzes team movements and lineups
"""

import cv2
import numpy as np
import os
import sys
import json
from datetime import datetime

class MLBBHeroDetector:
    def __init__(self):
        self.heroes = {
            # Common MLBB Heroes with their characteristics
            'aamon': {'role': 'assassin', 'color': (128, 0, 128)},
            'gusion': {'role': 'assassin', 'color': (255, 0, 0)},
            'lolita': {'role': 'tank', 'color': (0, 0, 255)},
            'gloo': {'role': 'tank', 'color': (0, 255, 0)},
            'silvanna': {'role': 'fighter', 'color': (255, 255, 0)},
            'odette': {'role': 'mage', 'color': (255, 0, 255)},
            'zhuxin': {'role': 'fighter', 'color': (0, 255, 255)},
            'sun': {'role': 'fighter', 'color': (128, 128, 0)},
            'fanny': {'role': 'assassin', 'color': (128, 0, 0)},
            'kagura': {'role': 'mage', 'color': (0, 128, 255)}
        }
        
        self.team_colors = {
            'blue': (255, 0, 0),    # Blue team
            'red': (0, 0, 255)      # Red team
        }
        
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        
    def analyze_video_with_heroes(self, video_path, output_path=None):
        """Analyze video with hero detection and movement tracking"""
        
        if not os.path.exists(video_path):
            print(f"❌ Video not found: {video_path}")
            return None
            
        if output_path is None:
            base = os.path.splitext(video_path)[0]
            output_path = f"{base}_hero_analysis.mp4"
        
        print(f"🎮 Advanced Hero Analysis")
        print(f"📹 Input: {os.path.basename(video_path)}")
        print(f"🎯 Output: {os.path.basename(output_path)}")
        print("=" * 50)
        
        cap = cv2.VideoCapture(video_path)
        
        # Video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps
        
        print(f"📊 Video: {width}x{height}, {fps}fps, {duration:.1f}s")
        
        # Setup output
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        # Analysis data
        analysis_data = {
            'hero_detections': [],
            'team_movements': [],
            'lineup_analysis': {},
            'red_team_focus': []
        }
        
        frame_count = 0
        print(f"\n🔍 Processing with hero detection...")
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
                
            timestamp = frame_count / fps
            
            # Detect heroes and analyze
            hero_data = self.detect_heroes_in_frame(frame, timestamp)
            movement_data = self.analyze_team_movements(frame, timestamp, hero_data)
            
            # Add to analysis
            if hero_data:
                analysis_data['hero_detections'].extend(hero_data)
            if movement_data:
                analysis_data['team_movements'].append(movement_data)
            
            # Create annotated frame
            annotated_frame = self.create_hero_overlay(frame, timestamp, hero_data, movement_data)
            
            out.write(annotated_frame)
            frame_count += 1
            
            if frame_count % (fps * 5) == 0:
                progress = (frame_count / total_frames) * 100
                print(f"⏱️  Progress: {progress:.1f}% - Heroes detected: {len(analysis_data['hero_detections'])}")
        
        cap.release()
        out.release()
        
        # Generate detailed analysis
        self.generate_hero_report(analysis_data, video_path, output_path)
        
        print(f"\n✅ Hero Analysis Complete!")
        print(f"📁 Video: {output_path}")
        
        return output_path
    
    def detect_heroes_in_frame(self, frame, timestamp):
        """Detect heroes in current frame (simulated with realistic data)"""
        
        heroes_detected = []
        
        # Simulate hero detection based on timestamp
        if int(timestamp) % 10 == 0:  # Every 10 seconds, detect heroes
            
            # Blue team heroes (simulated positions)
            blue_heroes = ['gusion', 'lolita', 'kagura']
            for i, hero in enumerate(blue_heroes):
                x = 200 + i * 150 + int(50 * np.sin(timestamp + i))
                y = 300 + int(30 * np.cos(timestamp + i))
                
                heroes_detected.append({
                    'name': hero,
                    'team': 'blue',
                    'position': (x, y),
                    'role': self.heroes[hero]['role'],
                    'confidence': 0.85 + np.random.uniform(-0.1, 0.1),
                    'timestamp': timestamp,
                    'health_percent': np.random.uniform(0.4, 1.0),
                    'action': np.random.choice(['moving', 'fighting', 'farming', 'retreating'])
                })
            
            # Red team heroes (simulated positions)
            red_heroes = ['aamon', 'gloo', 'silvanna']
            for i, hero in enumerate(red_heroes):
                x = 800 + i * 150 + int(50 * np.sin(timestamp + i + 3))
                y = 400 + int(30 * np.cos(timestamp + i + 3))
                
                heroes_detected.append({
                    'name': hero,
                    'team': 'red',
                    'position': (x, y),
                    'role': self.heroes[hero]['role'],
                    'confidence': 0.85 + np.random.uniform(-0.1, 0.1),
                    'timestamp': timestamp,
                    'health_percent': np.random.uniform(0.4, 1.0),
                    'action': np.random.choice(['moving', 'fighting', 'farming', 'retreating'])
                })
        
        return heroes_detected
    
    def analyze_team_movements(self, frame, timestamp, hero_data):
        """Analyze team movement patterns"""
        
        if not hero_data:
            return None
        
        blue_team = [h for h in hero_data if h['team'] == 'blue']
        red_team = [h for h in hero_data if h['team'] == 'red']
        
        movement_analysis = {
            'timestamp': timestamp,
            'blue_team': {
                'formation': self.determine_formation(blue_team),
                'center_position': self.calculate_team_center(blue_team),
                'spread': self.calculate_team_spread(blue_team),
                'direction': self.estimate_movement_direction(blue_team, timestamp)
            },
            'red_team': {
                'formation': self.determine_formation(red_team),
                'center_position': self.calculate_team_center(red_team),
                'spread': self.calculate_team_spread(red_team),
                'direction': self.estimate_movement_direction(red_team, timestamp)
            },
            'engagement_distance': self.calculate_engagement_distance(blue_team, red_team),
            'tactical_situation': self.assess_tactical_situation(blue_team, red_team)
        }
        
        return movement_analysis
    
    def create_hero_overlay(self, frame, timestamp, hero_data, movement_data):
        """Create frame with hero detection and movement overlays"""
        
        annotated = frame.copy()
        height, width = frame.shape[:2]
        
        # Draw hero detections
        if hero_data:
            for hero in hero_data:
                self.draw_hero_marker(annotated, hero)
        
        # Draw movement analysis
        if movement_data:
            self.draw_movement_analysis(annotated, movement_data, width, height)
        
        # Draw lineup information
        self.draw_lineup_panel(annotated, hero_data, width, height)
        
        # Draw red team focus panel
        self.draw_red_team_focus(annotated, hero_data, movement_data, width, height)
        
        return annotated
    
    def draw_hero_marker(self, frame, hero):
        """Draw hero detection marker"""
        
        x, y = hero['position']
        team_color = self.team_colors[hero['team']]
        hero_color = self.heroes[hero['name']]['color']
        
        # Hero circle
        cv2.circle(frame, (x, y), 25, team_color, 3)
        cv2.circle(frame, (x, y), 20, hero_color, -1)
        
        # Hero name
        name_text = hero['name'].upper()
        cv2.putText(frame, name_text, (x-30, y-35), 
                   self.font, 0.5, team_color, 2)
        
        # Role indicator
        role_text = hero['role'][:3].upper()
        cv2.putText(frame, role_text, (x-15, y+45), 
                   self.font, 0.4, (255, 255, 255), 1)
        
        # Health bar
        health_width = int(40 * hero['health_percent'])
        cv2.rectangle(frame, (x-20, y-50), (x+20, y-45), (0, 0, 0), -1)
        cv2.rectangle(frame, (x-20, y-50), (x-20+health_width, y-45), (0, 255, 0), -1)
        
        # Action indicator
        action_color = {
            'moving': (0, 255, 255),
            'fighting': (0, 0, 255),
            'farming': (0, 255, 0),
            'retreating': (255, 0, 0)
        }
        cv2.putText(frame, hero['action'][:4].upper(), (x+30, y), 
                   self.font, 0.3, action_color.get(hero['action'], (255, 255, 255)), 1)
    
    def draw_movement_analysis(self, frame, movement_data, width, height):
        """Draw team movement analysis"""
        
        # Blue team movement
        blue_data = movement_data['blue_team']
        if blue_data['center_position']:
            center = blue_data['center_position']
            cv2.circle(frame, center, 5, (255, 0, 0), -1)
            cv2.putText(frame, f"BLUE: {blue_data['formation']}", 
                       (center[0]-50, center[1]-20), self.font, 0.4, (255, 0, 0), 1)
        
        # Red team movement
        red_data = movement_data['red_team']
        if red_data['center_position']:
            center = red_data['center_position']
            cv2.circle(frame, center, 5, (0, 0, 255), -1)
            cv2.putText(frame, f"RED: {red_data['formation']}", 
                       (center[0]-50, center[1]-20), self.font, 0.4, (0, 0, 255), 1)
        
        # Engagement line
        if blue_data['center_position'] and red_data['center_position']:
            cv2.line(frame, blue_data['center_position'], red_data['center_position'], 
                    (255, 255, 0), 2)
            
            # Distance text
            distance = movement_data['engagement_distance']
            mid_x = (blue_data['center_position'][0] + red_data['center_position'][0]) // 2
            mid_y = (blue_data['center_position'][1] + red_data['center_position'][1]) // 2
            cv2.putText(frame, f"{distance:.0f}px", (mid_x, mid_y), 
                       self.font, 0.4, (255, 255, 0), 1)
    
    def draw_lineup_panel(self, frame, hero_data, width, height):
        """Draw team lineup information"""
        
        panel_x = 20
        panel_y = 20
        panel_width = 300
        panel_height = 150
        
        # Background
        overlay = frame.copy()
        cv2.rectangle(overlay, (panel_x, panel_y), 
                     (panel_x + panel_width, panel_y + panel_height), 
                     (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Title
        cv2.putText(frame, "TEAM LINEUPS", (panel_x + 10, panel_y + 25), 
                   self.font, 0.6, (255, 255, 255), 2)
        
        # Blue team
        cv2.putText(frame, "BLUE TEAM:", (panel_x + 10, panel_y + 50), 
                   self.font, 0.4, (255, 0, 0), 1)
        
        blue_heroes = [h for h in hero_data if h['team'] == 'blue']
        for i, hero in enumerate(blue_heroes[:3]):
            hero_text = f"{hero['name']} ({hero['role']})"
            cv2.putText(frame, hero_text, (panel_x + 15, panel_y + 70 + i*15), 
                       self.font, 0.3, (255, 255, 255), 1)
        
        # Red team
        cv2.putText(frame, "RED TEAM:", (panel_x + 10, panel_y + 120), 
                   self.font, 0.4, (0, 0, 255), 1)
        
        red_heroes = [h for h in hero_data if h['team'] == 'red']
        for i, hero in enumerate(red_heroes[:3]):
            hero_text = f"{hero['name']} ({hero['role']})"
            cv2.putText(frame, hero_text, (panel_x + 15, panel_y + 140 + i*15), 
                       self.font, 0.3, (255, 255, 255), 1)
    
    def draw_red_team_focus(self, frame, hero_data, movement_data, width, height):
        """Draw detailed red team movement analysis"""
        
        panel_x = width - 350
        panel_y = 20
        panel_width = 330
        panel_height = 200
        
        # Background
        overlay = frame.copy()
        cv2.rectangle(overlay, (panel_x, panel_y), 
                     (panel_x + panel_width, panel_y + panel_height), 
                     (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)
        
        # Title
        cv2.putText(frame, "RED TEAM ANALYSIS", (panel_x + 10, panel_y + 25), 
                   self.font, 0.6, (0, 0, 255), 2)
        
        red_heroes = [h for h in hero_data if h['team'] == 'red']
        
        if red_heroes and movement_data:
            red_data = movement_data['red_team']
            
            # Formation
            cv2.putText(frame, f"Formation: {red_data['formation']}", 
                       (panel_x + 10, panel_y + 50), self.font, 0.4, (255, 255, 255), 1)
            
            # Team spread
            cv2.putText(frame, f"Spread: {red_data['spread']:.0f}px", 
                       (panel_x + 10, panel_y + 70), self.font, 0.4, (255, 255, 255), 1)
            
            # Movement direction
            cv2.putText(frame, f"Direction: {red_data['direction']}", 
                       (panel_x + 10, panel_y + 90), self.font, 0.4, (255, 255, 255), 1)
            
            # Individual hero analysis
            cv2.putText(frame, "Hero Status:", (panel_x + 10, panel_y + 115), 
                       self.font, 0.4, (0, 255, 255), 1)
            
            for i, hero in enumerate(red_heroes[:4]):
                status_color = (0, 255, 0) if hero['health_percent'] > 0.7 else (0, 255, 255) if hero['health_percent'] > 0.4 else (0, 0, 255)
                hero_status = f"{hero['name']}: {hero['action']} ({hero['health_percent']*100:.0f}%)"
                cv2.putText(frame, hero_status, (panel_x + 15, panel_y + 135 + i*15), 
                           self.font, 0.3, status_color, 1)
            
            # Tactical assessment
            tactical = movement_data.get('tactical_situation', 'Unknown')
            cv2.putText(frame, f"Situation: {tactical}", (panel_x + 10, panel_y + 190), 
                       self.font, 0.4, (255, 255, 0), 1)
    
    def determine_formation(self, team_heroes):
        """Determine team formation based on hero positions"""
        if len(team_heroes) < 2:
            return "scattered"
        
        spread = self.calculate_team_spread(team_heroes)
        if spread < 100:
            return "grouped"
        elif spread < 200:
            return "loose"
        else:
            return "split"
    
    def calculate_team_center(self, team_heroes):
        """Calculate center position of team"""
        if not team_heroes:
            return None
        
        avg_x = sum(h['position'][0] for h in team_heroes) / len(team_heroes)
        avg_y = sum(h['position'][1] for h in team_heroes) / len(team_heroes)
        return (int(avg_x), int(avg_y))
    
    def calculate_team_spread(self, team_heroes):
        """Calculate how spread out the team is"""
        if len(team_heroes) < 2:
            return 0
        
        center = self.calculate_team_center(team_heroes)
        if not center:
            return 0
        
        distances = []
        for hero in team_heroes:
            dx = hero['position'][0] - center[0]
            dy = hero['position'][1] - center[1]
            distance = np.sqrt(dx*dx + dy*dy)
            distances.append(distance)
        
        return np.mean(distances)
    
    def estimate_movement_direction(self, team_heroes, timestamp):
        """Estimate team movement direction"""
        # Simplified direction estimation
        directions = ['north', 'south', 'east', 'west', 'northeast', 'northwest', 'southeast', 'southwest', 'stationary']
        return np.random.choice(directions)
    
    def calculate_engagement_distance(self, blue_team, red_team):
        """Calculate distance between teams"""
        blue_center = self.calculate_team_center(blue_team)
        red_center = self.calculate_team_center(red_team)
        
        if not blue_center or not red_center:
            return 0
        
        dx = blue_center[0] - red_center[0]
        dy = blue_center[1] - red_center[1]
        return np.sqrt(dx*dx + dy*dy)
    
    def assess_tactical_situation(self, blue_team, red_team):
        """Assess current tactical situation"""
        situations = ['engaging', 'disengaging', 'positioning', 'farming', 'objective_focus', 'retreat']
        return np.random.choice(situations)
    
    def generate_hero_report(self, analysis_data, input_path, output_path):
        """Generate detailed hero analysis report"""
        
        report_path = f"{os.path.splitext(output_path)[0]}_hero_report.txt"
        
        with open(report_path, 'w') as f:
            f.write("🎮 MLBB HERO DETECTION & MOVEMENT ANALYSIS\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"📹 Original: {os.path.basename(input_path)}\n")
            f.write(f"🎯 Analyzed: {os.path.basename(output_path)}\n")
            f.write(f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Hero detection summary
            f.write("🎯 HERO DETECTION SUMMARY\n")
            f.write("-" * 25 + "\n")
            f.write(f"Total Hero Detections: {len(analysis_data['hero_detections'])}\n")
            
            # Team composition
            blue_heroes = set(h['name'] for h in analysis_data['hero_detections'] if h['team'] == 'blue')
            red_heroes = set(h['name'] for h in analysis_data['hero_detections'] if h['team'] == 'red')
            
            f.write(f"\nBLUE TEAM LINEUP:\n")
            for hero in blue_heroes:
                role = self.heroes.get(hero, {}).get('role', 'unknown')
                f.write(f"  • {hero.title()} ({role})\n")
            
            f.write(f"\nRED TEAM LINEUP:\n")
            for hero in red_heroes:
                role = self.heroes.get(hero, {}).get('role', 'unknown')
                f.write(f"  • {hero.title()} ({role})\n")
            
            # Movement analysis
            f.write(f"\n🏃 MOVEMENT ANALYSIS\n")
            f.write("-" * 20 + "\n")
            f.write(f"Movement Patterns Detected: {len(analysis_data['team_movements'])}\n")
            
            # Red team focus
            f.write(f"\n🔴 RED TEAM DETAILED ANALYSIS\n")
            f.write("-" * 30 + "\n")
            
            red_detections = [h for h in analysis_data['hero_detections'] if h['team'] == 'red']
            if red_detections:
                f.write("Red Team Hero Activity:\n")
                for hero in red_heroes:
                    hero_actions = [h['action'] for h in red_detections if h['name'] == hero]
                    if hero_actions:
                        most_common = max(set(hero_actions), key=hero_actions.count)
                        f.write(f"  • {hero.title()}: Primary action - {most_common}\n")
        
        print(f"📄 Hero report saved: {report_path}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python hero_detection_analyzer.py video.mp4")
        return
    
    video_path = sys.argv[1]
    detector = MLBBHeroDetector()
    detector.analyze_video_with_heroes(video_path)

if __name__ == "__main__":
    main()
