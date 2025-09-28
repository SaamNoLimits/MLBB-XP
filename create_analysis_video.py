#!/usr/bin/env python3
"""
Simple script to create tactical analysis MP4 from your MLBB video
Just run: python create_analysis_video.py your_video.mp4
"""

import sys
import os

def main():
    print("🎮 MLBB Tactical Analysis Video Creator")
    print("=" * 45)
    
    if len(sys.argv) < 2:
        print("❌ Please provide your video file!")
        print("\n📋 Usage:")
        print("   python create_analysis_video.py your_video.mp4")
        print("\n📁 Example:")
        print("   python create_analysis_video.py my_highlight.mp4")
        print("\n🎯 This will create: my_highlight_tactical_analysis.mp4")
        return
    
    input_video = sys.argv[1]
    
    if not os.path.exists(input_video):
        print(f"❌ Video file not found: {input_video}")
        print("💡 Make sure the file is in the current directory or provide full path")
        return
    
    print(f"📹 Input Video: {input_video}")
    
    # Import and run the annotator
    try:
        from mlbb_video_annotator import MLBBVideoAnnotator
        
        annotator = MLBBVideoAnnotator()
        output_video = annotator.annotate_video(input_video)
        
        if output_video:
            print(f"\n🎉 SUCCESS! Your tactical analysis video is ready!")
            print(f"📁 Output: {output_video}")
            print(f"\n🎯 Your video now includes:")
            print(f"   ✅ Real-time tactical overlays")
            print(f"   ✅ Vulnerability warnings (Red/Orange/Yellow)")
            print(f"   ✅ Movement analysis indicators")
            print(f"   ✅ Risk assessment meter")
            print(f"   ✅ Event timeline at bottom")
            print(f"   ✅ Formation analysis panel")
            print(f"   ✅ Active events display")
            
            print(f"\n📊 What the colors mean:")
            print(f"   🔴 Red: High priority vulnerabilities/poor movements")
            print(f"   🟠 Orange: Medium priority issues")
            print(f"   🟡 Yellow: Low priority issues/cautions")
            print(f"   🟢 Green: Good movements/low risk")
            print(f"   🟣 Purple: Objective attempts")
            print(f"   🔵 Cyan: Gank attempts")
            print(f"   🟪 Magenta: Teamfights")
            
            print(f"\n💡 Pro tip: Watch for the risk meter on the bottom right!")
            
        else:
            print("❌ Failed to create analysis video")
            
    except ImportError:
        print("❌ Missing required modules. The annotator needs OpenCV and NumPy.")
        print("💡 Try installing with: pip install opencv-python numpy")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
