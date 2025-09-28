# 🎬 MLBB Tactical Analysis - MP4 Output Guide

Create **football-style tactical analysis videos** with visual overlays on your Mobile Legends gameplay!

## 🚀 Quick Start

### Simple Method (Recommended)
```bash
python3 create_analysis_video.py your_video.mp4
```

### Advanced Method
```bash
python3 mlbb_video_annotator.py your_video.mp4 custom_output_name.mp4
```

## 🎯 What You Get

Your original MP4 video with **professional tactical overlays** including:

### 📊 **Real-Time Analysis Panel** (Top-Right)
- Current game time
- Active formation type
- Number of ongoing events
- Semi-transparent overlay

### ⚠️ **Vulnerability Warnings** (Left Side)
- **🔴 RED**: High priority issues (overextension, poor positioning)
- **🟠 ORANGE**: Medium priority issues (timing problems)
- **🟡 YELLOW**: Low priority issues (minor positioning)
- Real-time recommendations

### 🎯 **Event Indicators** (Bottom-Left)
- **🟪 Teamfights**: 5v5 engagements
- **🔵 Ganks**: Ambush attempts  
- **🟣 Objectives**: Turtle/Lord attempts
- **🟢 Rotations**: Team movements

### 📈 **Risk Assessment Meter** (Bottom-Right)
- **Green**: Low risk (0-30%)
- **Yellow**: Medium risk (30-60%)
- **Red**: High risk (60-100%)
- Real-time danger evaluation

### ⏱️ **Event Timeline** (Bottom)
- White line shows video progress
- Colored dots mark key events
- Yellow cursor shows current position

### 🏗️ **Formation Analysis** (Center-Top)
- Current team formation display
- Movement efficiency indicators
- Rotation quality assessment

## 🎨 Visual Legend

### 🎯 **Event Colors**
- **🟪 Magenta**: Teamfights
- **🔵 Cyan**: Gank attempts
- **🟣 Purple**: Objective attempts (Turtle/Lord)
- **🟢 Green**: Excellent rotations
- **🟡 Yellow**: Good rotations
- **🔴 Red**: Poor rotations

### ⚠️ **Vulnerability Severity**
- **🔴 High**: Immediate danger (overextension, isolation)
- **🟠 Medium**: Positioning issues, timing problems
- **🟡 Low**: Minor improvements needed

### 📊 **Risk Levels**
- **🟢 Low (0-30%)**: Safe positioning
- **🟡 Medium (30-60%)**: Moderate danger
- **🔴 High (60-100%)**: High danger, immediate action needed

## 📋 Example Output Features

### During a Teamfight (35s mark):
```
📊 Analysis Panel:
   Time: 00:35
   Formation: Teamfight
   Active Events: 2

⚠️ Vulnerabilities:
   • Carry overextended (HIGH)
   • No escape route (MEDIUM)

🎯 Events:
   • 5v5 Teamfight Engagement
   • Gank Attempt Detected

📈 Risk Meter: 85% (HIGH RISK)
```

### During Rotation (1:20 mark):
```
📊 Analysis Panel:
   Time: 01:20
   Formation: Split Push
   Active Events: 1

🎯 Movement:
   → GOOD ROTATION (Top to Mid)

📈 Risk Meter: 25% (LOW RISK)
```

## 🎬 Sample Timeline

```
00:00 ────●────────●────────●──── 03:00
      Gank    Teamfight    Lord
```

- **●** = Key events marked on timeline
- **Yellow cursor** = Current playback position
- **Colored dots** = Different event types

## 🔧 Technical Details

### Input Requirements
- **Format**: MP4, AVI, MOV, MKV
- **Quality**: Any resolution (720p+ recommended)
- **Duration**: Any length (longer videos take more time)
- **Content**: Clear MLBB gameplay with visible UI

### Output Specifications
- **Format**: MP4 (H.264)
- **Quality**: Same as input
- **Size**: ~20-30% larger than original
- **Processing Time**: ~1-2 minutes per minute of video

### File Naming
```
Input:  my_gameplay.mp4
Output: my_gameplay_tactical_analysis.mp4
Summary: my_gameplay_tactical_analysis_summary.txt
```

## 🎯 Analysis Features Explained

### 🏗️ **Formation Detection**
- **Split Push**: 4-1 formation with side lane pressure
- **Teamfight**: 5v5 grouped formation
- **Pick-off**: Scattered formation hunting isolated enemies
- **Turtle Control**: Formation focused around turtle pit
- **Lord Attempt**: Formation attempting lord

### 📊 **Movement Analysis**
- **Excellent**: Perfect timing and positioning
- **Good**: Solid execution with minor issues
- **Poor**: Suboptimal timing or positioning

### ⚠️ **Vulnerability Types**
- **Overextension**: Heroes too far from team/safety
- **Positioning**: Poor placement during fights
- **Vision**: Lack of ward coverage
- **Timing**: Wrong moment for objectives

### 🎯 **Event Detection**
- **Teamfights**: 5v5 engagements lasting 5-10 seconds
- **Ganks**: 2v1 or 3v1 ambush attempts
- **Objectives**: Turtle/Lord/Tower attempts
- **Rotations**: Team movement between lanes

## 💡 Pro Tips for Best Results

### 🎬 **Recording Tips**
1. **Show Full UI**: Include minimap, skill bars, and health bars
2. **Stable Camera**: Avoid excessive camera movement
3. **Clear Quality**: Use highest recording settings
4. **Good Lighting**: Ensure clear visibility of all elements

### 🎯 **Analysis Focus Areas**
1. **Teamfights**: Major 5v5 engagements
2. **Objective Control**: Turtle and Lord attempts
3. **Ganking Patterns**: Ambush setups and escapes
4. **Map Movement**: Rotation efficiency and timing

### 📊 **Interpretation Guide**
- **High Risk Periods**: Look for red warnings and high risk meter
- **Good Plays**: Green indicators and low risk levels
- **Learning Moments**: Orange/yellow warnings with recommendations
- **Key Events**: Timeline markers show critical moments

## 🔍 Troubleshooting

### Video Processing Issues
```bash
# Check if video file is valid
python3 -c "import cv2; cap = cv2.VideoCapture('your_video.mp4'); print('Valid:', cap.isOpened())"
```

### Common Problems
- **Slow Processing**: Large files take longer, try shorter clips first
- **No Overlays**: Ensure OpenCV is installed: `pip install opencv-python`
- **Poor Quality**: Use higher resolution source videos
- **Missing Events**: Ensure clear gameplay footage with visible UI

### Performance Optimization
```bash
# For faster processing (lower quality)
python3 mlbb_video_annotator.py input.mp4 output.mp4 --fast

# For better quality (slower processing)
python3 mlbb_video_annotator.py input.mp4 output.mp4 --quality
```

## 📱 Mobile vs PC Recordings

### 📱 **Mobile Recordings**
- ✅ Usually have clear UI elements
- ✅ Good for highlight clips
- ⚠️ May have lower resolution
- 💡 **Tip**: Use landscape mode for better analysis

### 💻 **PC Recordings**
- ✅ Higher resolution and quality
- ✅ Better for detailed analysis
- ✅ Clearer minimap visibility
- 💡 **Tip**: Include full game UI in recording area

## 🎮 Football-Style Analysis Explained

Our system applies **professional sports analysis** techniques to Mobile Legends:

### 🏈 **Football Concepts → MLBB**
- **Formation Analysis** → Team positioning patterns
- **Player Tracking** → Hero movement and positioning
- **Heat Maps** → Map control and territory
- **Tactical Overlays** → Real-time strategic information
- **Performance Metrics** → Risk assessment and efficiency
- **Video Analysis** → Frame-by-frame tactical breakdown

### 📊 **Professional Features**
- **Real-time Overlays**: Like TV sports broadcasts
- **Risk Assessment**: Continuous danger evaluation
- **Formation Recognition**: Automatic tactical pattern detection
- **Event Timeline**: Key moment identification
- **Vulnerability Analysis**: Weakness detection and recommendations

## 🎉 Ready to Create Your Analysis Video?

```bash
# Simple command to get started:
python3 create_analysis_video.py your_awesome_gameplay.mp4

# Wait for processing...
# Enjoy your professional tactical analysis video! 🎬
```

Your video will have **professional-grade tactical overlays** just like football match analysis on TV! 🏆
