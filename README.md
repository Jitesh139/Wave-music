# Wave-music | AirWave PC

**Turn hand movements into musical expression — using an ordinary webcam or smartphone.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![MediaPipe](https://img.shields.io/badge/Hand%20Tracking-MediaPipe-0097A7)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8)
![MIDI](https://img.shields.io/badge/MIDI-Supported-555555)

Wave-music is a real-time gesture-controlled musical instrument inspired by ROLI Airwave. It combines computer vision, digital sound synthesis and MIDI to let musicians shape sound through natural hand movements without specialized infrared hardware.

Play notes using your computer or USB MIDI keyboard while your hand controls the character of the sound.

## Features

- Real-time hand tracking using MediaPipe and OpenCV.
- Six expressive gestures controlling a built-in synthesizer.
- Computer keyboard and USB MIDI keyboard input.
- Smartphone camera support over Wi-Fi or through a virtual webcam.
- MIDI output to compatible digital audio workstations (DAWs).
- Interactive Chladni standing-wave visualization in your browser.
- Built-in drum controls, tempo adjustment and sustain.
- Offline audio and gesture tests.

## Gesture controls

| Gesture | Hand movement | Sound effect |
| --- | --- | --- |
| Raise | Move up or down | Intensity, level, drive, resonance and note velocity |
| Tilt | Twist like a knob | Filter cutoff, from dark to bright |
| Glide | Move left or right | Blend keys and pad layers; stereo position |
| Slide | Move toward or away from the camera | Chorus and reverb |
| Flex | Point wrist down | Vibrato and wah |
| Grasp | Close your fist | Sustain notes |

## How it works

```mermaid
flowchart LR
    A[Webcam or phone] --> B[OpenCV]
    B --> C[MediaPipe hand tracking]
    C --> D[Gesture mapping]
    D --> E[Built-in synthesizer]
    F[PC or MIDI keyboard] --> E
    E --> G[Audio output]
    D --> H[Browser visualizer]
    D --> I[Optional MIDI output]
    F --> I
```

## Getting started

You need Python, a webcam or compatible phone camera, and an audio output device. A USB MIDI keyboard is optional.

```bash
git clone https://github.com/Jitesh139/Wave-music.git
cd Wave-music
pip install -r requirements.txt
python airwave.py
```

Select your camera at startup and position your hand in a well-lit area.

## Keyboard controls

| Keys | Action |
| --- | --- |
| A S D F G H J K | Play notes C4–C5 |
| Z X C V B N M | Play notes C3–B3 |
| [ and ] | Change octave |
| Q W E R T Y | Toggle drum beats |
| 1–7 | Set BPM |
| Space | Sustain |
| Tab | Recalibrate hand depth |
| Esc | Quit |

USB MIDI keyboards are detected automatically.

## Chladni visualizer

```bash
python airwave.py --visual
```

Open [localhost:8420](http://127.0.0.1:8420) to see a standing-wave pattern inspired by sand on a vibrating plate. Raise and Tilt select the wave mode, Slide controls motion speed, and Grasp freezes the pattern. When no hand is detected, the mouse controls the visualization.

To run the visualizer independently with simulated gestures:

```bash
python visualizer.py
```

## Use your phone as a camera

**Android over Wi-Fi:** Start the server in IP Webcam and use the address shown in the app:

```bash
python airwave.py --source 192.168.x.x:8080
```

**Android or iPhone:** Use DroidCam, Iriun or Camo with its desktop client to make your phone available as a camera. DroidCam also supports a direct stream:

```bash
python airwave.py --source http://192.168.x.x:4747/video
```

Replace the example address with your phone's actual local address. Keep the camera stable and your hand well lit.

## Connect to a DAW

On Windows, install loopMIDI, create a virtual MIDI port and run:

```bash
python airwave.py --midi loopMIDI
```

Notes are transmitted on MIDI channel 1. Map these continuous controller (CC) messages in your DAW:

| Gesture | MIDI CC |
| --- | --- |
| Raise | 11 |
| Tilt | 74 |
| Glide | 1 |
| Slide | 91 |
| Flex | 21 |
| Grasp | 20 |
| Sustain | 64 |

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python | Application and gesture logic |
| OpenCV | Camera capture |
| MediaPipe | Hand landmark detection |
| NumPy and SciPy | Digital signal processing |
| sounddevice | Audio playback |
| Pygame | Keyboard and MIDI input |
| HTML and Python HTTP server | Browser visualization |

## Project structure

| File | Responsibility |
| --- | --- |
| `airwave.py` | Main application and input coordination |
| `camera.py` | Camera and phone stream handling |
| `gestures.py` | Gesture calculations |
| `synth.py` | Sound synthesis and audio processing |
| `visualizer.py` | Local visualization server |
| `visualizer.html` | Browser-based wave visualization |
| `test_airwave.py` | Offline audio and gesture tests |
| `requirements.txt` | Python dependencies |

## Testing

```bash
python test_airwave.py
```

Alternatively, install pytest and run:

```bash
pip install pytest
python -m pytest -q
```

The tests check sound changes such as filter brightness, loudness, layer blending, stereo positioning, reverb, vibrato and sustain, along with gesture calculations.

## Current limitations

Unlike dedicated Airwave hardware, Wave-music tracks one hand and estimates depth from apparent hand size rather than measuring it with infrared depth cameras. Tracking quality depends on camera placement and lighting.

## Contributing

Ideas, bug reports and improvements are welcome through [GitHub Issues](https://github.com/Jitesh139/Wave-music/issues).

## Author

Developed by [Jitesh Verma](https://github.com/Jitesh139).

Inspired by ROLI Airwave. This is an independent software project, not an official ROLI product.
