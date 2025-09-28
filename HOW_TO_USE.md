# 🎮 How to Analyze Your MLBB Video

## Quick Start (No Dependencies Required!)

### Step 1: Place Your Video
Put your MP4 video file in the `/home/saamnolimits/Desktop/datamlbb/` folder

### Step 2: Run Analysis
```bash
cd /home/saamnolimits/Desktop/datamlbb
python3 analyze_your_video.py your_video_name.mp4
```

### Step 3: Get Results
The analysis will create two files:
- `your_video_name_analysis.json` - Detailed technical data
- `your_video_name_summary.txt` - Human-readable report

## 📊 What You'll Get

### 🎯 **Movement Analysis**
- Team rotation patterns
- Individual hero positioning
- Formation changes during fights
- Movement efficiency ratings

### ⚠️ **Vulnerability Detection**
- **Overextension**: Heroes too far from safety
- **Poor Positioning**: Suboptimal placement during fights  
- **Vision Gaps**: Areas lacking ward coverage
- **Timing Issues**: Wrong moment for objectives

### 📈 **Tactical Insights**
- Teamfight engagement analysis
- Gank attempt detection
- Objective control assessment
- Risk level evaluation

### 💡 **Recommendations**
- Positioning improvements
- Vision control suggestions
- Teamfight coordination tips
- Macro decision guidance

## 📋 Example Output

```
🎮 MOBILE LEGENDS BANG BANG - VIDEO ANALYSIS REPORT
============================================================

📹 Video: my_highlight.mp4
⏱️ Duration: 180.5 seconds
📊 Resolution: 1920x1080
🎯 Analysis Date: 2025-01-08T21:41:00

📈 ANALYSIS SUMMARY
--------------------
• Events Detected: 12
• Vulnerabilities Found: 8
• Movement Patterns: 15
• Risk Level: HIGH

⚠️ VULNERABILITIES DETECTED
-------------------------
1. [HIGH] Hero overextended without vision
   Time: 45.2s | Recommendation: Ward river bushes and play closer to tower

2. [MEDIUM] Carry positioned too forward during teamfight
   Time: 78.5s | Recommendation: Stay behind tank and maintain safe distance

💡 TACTICAL RECOMMENDATIONS
-------------------------
1. [HIGH] Vision
   Improve ward placement and map awareness to prevent ganks

2. [HIGH] Positioning
   Focus on maintaining proper formation and safe distances during fights
```

## 🎬 Video Requirements

### ✅ **Supported Formats**
- MP4 (recommended)
- AVI, MOV, MKV also work

### ✅ **Quality Tips**
- Clear gameplay footage
- Visible minimap and UI
- Stable recording (avoid shaky cam)
- Good lighting/contrast

### ⚠️ **File Size**
- Works with any size
- Larger files take longer to process
- Typical highlight (2-3 minutes): ~30 seconds processing

## 🔧 Troubleshooting

### Video Won't Load
```bash
# Check if file exists
ls -la your_video.mp4

# Check file format
file your_video.mp4
```

### Python Not Found
```bash
# Try python3 instead
python3 analyze_your_video.py your_video.mp4

# Or check Python installation
which python3
```

### Permission Issues
```bash
# Make script executable
chmod +x analyze_your_video.py
```

## 🚀 Advanced Usage

### Analyze Multiple Videos
```bash
# Analyze all MP4 files in folder
for video in *.mp4; do
    python3 analyze_your_video.py "$video"
done
```

### Custom Output Location
```bash
# The script automatically saves results next to your video file
# Example: if video is "gameplay.mp4"
# Results: "gameplay_analysis.json" and "gameplay_summary.txt"
```

## 📱 Mobile Recordings

### Recording Tips for Best Analysis
1. **Show Full Screen**: Include minimap and skill bars
2. **Stable Position**: Avoid moving camera too much
3. **Clear Quality**: Use highest recording settings
4. **Good Timing**: Capture key moments (teamfights, ganks, objectives)

### Recommended Recording Apps
- **Android**: AZ Screen Recorder, Mobizen
- **iOS**: Built-in screen recording
- **PC**: OBS Studio, Bandicam

## 🎯 What the Analysis Focuses On

### 🏗️ **Formation Analysis**
- Split push (4-1 formation)
- Teamfight grouping (5v5)
- Pick-off positioning
- Objective control setup

### 🗺️ **Map Control**
- Lane dominance
- Jungle territory
- River control
- Vision coverage

### ⚡ **Engagement Patterns**
- Initiation timing
- Focus fire coordination
- Escape routes
- Counter-engagement

### 🎪 **Special Situations**
- Lord/Turtle attempts
- Base defense
- Comeback mechanics
- Late game positioning

## 💡 Pro Tips

1. **Record Key Moments**: Focus on teamfights, ganks, and objectives
2. **Include Context**: Show events leading up to big plays
3. **Multiple Angles**: If possible, include both main view and minimap focus
4. **Clean Audio**: Mute background music for better processing

## 🤝 Need Help?

The analysis is designed to work automatically, but if you encounter issues:

1. Check that your video file is not corrupted
2. Ensure the video shows actual MLBB gameplay
3. Try with a shorter clip first (1-2 minutes)
4. Make sure you have enough disk space for processing

**Ready to analyze? Just run:**
```bash
python3 analyze_your_video.py your_awesome_gameplay.mp4
```

🎮 **Happy Analyzing!**
