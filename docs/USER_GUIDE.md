# AI Sign Language Translator - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Interface Overview](#interface-overview)
3. [Basic Usage](#basic-usage)
4. [Advanced Features](#advanced-features)
5. [Troubleshooting](#troubleshooting)
6. [Tips & Best Practices](#tips--best-practices)

---

## Getting Started

### Installation
1. Download the installer from the releases page
2. Run `AISignLanguageTranslator_Setup_v1.0.0.exe`
3. Follow the installation wizard
4. Launch from the Start Menu

### First Run
When you first launch the application:
1. You may be prompted to allow camera access - click "Allow"
2. The main window will open with the camera feed area on the left
3. The translation output panel will be on the right
4. Click "▶ Start Camera" to begin

---

## Interface Overview

### Main Window Components

#### 1. Menu Bar (Top)
- **File**: Export translations, exit application
- **View**: Toggle landmarks display, FPS counter
- **Settings**: Configure application preferences
- **Help**: Access user guide and about information

#### 2. Video Feed Panel (Left)
- **Live Video Display**: Shows your webcam feed with hand landmarks
- **Control Buttons**:
  - ▶ Start Camera: Begin video capture and detection
  - ⏹ Stop Camera: Stop video capture
  - 📷 Snapshot: Save current frame as image
- **Status Indicators**:
  - Gesture: Currently detected gesture
  - Confidence: Recognition confidence percentage
  - FPS: Frames per second

#### 3. Translation Panel (Right)
- **Current Word Display**: Shows letters being formed
- **Translated Text**: Complete translated sentences
- **Control Buttons**:
  - Complete Word: Manually finish current word
  - Complete Sentence: Manually finish sentence
  - ↶ Undo Letter: Remove last letter
  - ✕ Clear All: Reset all translation

#### 4. Status Bar (Bottom)
- Shows application status and messages

---

## Basic Usage

### Starting Detection

1. **Click "Start Camera"**
   - The webcam feed will activate
   - You should see yourself in the video panel
   - If hands are visible, green landmarks will appear

2. **Position Yourself**
   - Sit 1-2 feet from the camera
   - Ensure good lighting (face the light source)
   - Keep hands in frame and clearly visible
   - Plain backgrounds work best

3. **Make Gestures**
   - Show ASL alphabet letters to spell words
   - Hold each gesture steady for 1-2 seconds
   - Wait for the gesture to be recognized
   - The detected gesture will appear in the status

### Spelling Words

**Example: Spelling "CAT"**

1. Make the gesture for 'C'
   - Hold steady for ~1 second
   - "C" appears in Current Word display

2. Make the gesture for 'A'
   - Hold steady
   - Current Word shows "CA"

3. Make the gesture for 'T'
   - Hold steady
   - Current Word shows "CAT"

4. Wait 2 seconds or click "Complete Word"
   - "CAT" moves to Translated Text
   - Current Word clears for next word

### Using Word Gestures

Some common words have dedicated gestures:
- HELLO
- GOODBYE
- THANK_YOU
- PLEASE
- YES / NO
- HELP

These appear instantly without spelling.

### Managing Translation

**Complete Word**
- Manually finish the current word being spelled
- Useful when you don't want to wait for timeout

**Complete Sentence**
- Finish the entire sentence
- Adds period and starts new sentence

**Undo Letter**
- Remove the last letter added
- Use if you made a mistake

**Clear All**
- Reset everything
- Start fresh translation

---

## Advanced Features

### Camera Settings

**Changing Camera** (if you have multiple cameras)
1. Go to Settings → Preferences
2. Select "Video" tab
3. Change "Camera Index" (0, 1, 2, etc.)
4. Click Save
5. Restart camera

**Adjusting Resolution**
- Higher resolution = better quality but more CPU usage
- Recommended: 1280x720
- For better performance: 640x480
- For maximum quality: 1920x1080

### Detection Tuning

**If gestures aren't being detected:**
1. Go to Settings → Preferences → Detection
2. Lower "Min Detection Confidence" (try 0.5)
3. Lower "Min Tracking Confidence" (try 0.3)

**If getting too many false detections:**
1. Increase "Min Detection Confidence" (try 0.8)
2. Increase "Min Tracking Confidence" (try 0.7)

### Recognition Settings

**Confidence Threshold**
- Higher = more accurate but may miss gestures
- Lower = more detections but less accurate
- Default: 0.7 (70%)
- Recommended range: 0.6 - 0.8

**Timeouts**
- **Word Timeout**: How long to wait before completing word
  - Too short: Words complete too quickly
  - Too long: Slow translation
  - Default: 2.0 seconds

- **Sentence Timeout**: How long before completing sentence
  - Default: 5.0 seconds
  - Adjust based on your signing speed

### Exporting Work

**Save Translation to File**
1. Go to File → Export Translation
2. Choose location and filename
3. Click Save
4. Opens as .txt file

**Save Snapshots**
1. Click "📷 Snapshot" button
2. Image saved to Documents/AISignTranslator/
3. Filename includes timestamp
4. Use for reference or documentation

---

## Troubleshooting

### Camera Issues

**Camera won't start**
- Check if another app is using the camera
- Try different camera index in settings
- Restart the application
- Check camera permissions in Windows Settings

**Poor video quality**
- Improve lighting
- Clean camera lens
- Increase resolution in settings
- Check camera focus

### Detection Issues

**Hands not detected**
- Ensure hands are fully in frame
- Improve lighting
- Avoid busy backgrounds
- Lower detection confidence threshold
- Keep hands at least 1 foot from camera

**Landmarks jittering**
- Hold hand steady
- Improve lighting
- Increase tracking confidence
- Ensure camera is stable

### Recognition Issues

**Wrong gestures detected**
- Hold gestures longer
- Make clearer hand shapes
- Increase confidence threshold
- Check gesture reference guide
- Improve lighting conditions

**Gestures not recognized**
- Lower confidence threshold
- Hold gesture steady for 2+ seconds
- Check if gesture is supported
- Ensure entire hand is visible
- Make sure fingers aren't overlapping

### Performance Issues

**Low FPS / Laggy**
- Lower video resolution
- Reduce max hands detection
- Close other applications
- Check CPU usage
- Update graphics drivers

**High CPU usage**
- Lower FPS setting
- Reduce resolution
- Detect fewer hands (set to 1)
- Disable ML model if enabled

---

## Tips & Best Practices

### For Best Results

1. **Lighting**
   - Face a window or light source
   - Avoid backlighting
   - Use consistent lighting
   - Avoid shadows on hands

2. **Background**
   - Use plain, solid backgrounds
   - Avoid skin-colored backgrounds
   - Keep background static
   - Remove clutter from view

3. **Hand Position**
   - Keep hands 1-2 feet from camera
   - Center hands in frame
   - Palm facing camera
   - Fingers clearly separated
   - Avoid hand overlap

4. **Signing Technique**
   - Hold each gesture steady
   - Make clear, distinct shapes
   - Pause between letters
   - Don't rush
   - Practice common gestures

5. **Environment**
   - Sit in stable position
   - Keep camera steady
   - Minimize movement
   - Quiet environment (less distraction)

### Keyboard Shortcuts

- `Ctrl+Q`: Quit application
- (More shortcuts in View menu)

### Workflow Suggestions

**For Spelling Mode:**
1. Start camera
2. Sign each letter clearly
3. Use "Complete Word" after each word
4. Use "Complete Sentence" periodically
5. Export when done

**For Quick Communication:**
1. Start camera
2. Use word gestures (HELLO, THANKS, etc.)
3. Combine with spelled words
4. Clear when starting new topic

---

## Gesture Reference

### ASL Alphabet
See standard ASL alphabet charts for hand shapes.

### Supported Complete Words
- HELLO - Salutation
- GOODBYE - Farewell
- THANK_YOU - Gratitude
- PLEASE - Polite request
- YES - Affirmative
- NO - Negative
- HELP - Request assistance
- SORRY - Apology
- LOVE - Affection
- FAMILY - Family reference

---

## Getting Help

If you encounter issues not covered in this guide:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review application logs (in AppData folder)
3. Report issues on GitHub
4. Contact support team

---

## Updates

The application may receive updates with:
- New gesture support
- Performance improvements
- Bug fixes
- New features

Check for updates regularly on the GitHub releases page.

---

*Happy signing! 🤟*
