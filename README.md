# talking_avatar
Create an animated avatar with real-time lip-synching to audio.

This project uses pure Python, with all the voice synthesis is done on the device (Raspberry Pi, no internet needed).

The program runs smoothly on Raspberry Pi 5, but also runs well on a Raspberry Pi 4.  As always with Raspberry Pi, use a high-quality SD card!

Essentially, the program works by leveraging:
  Piper tts to do speech synthesis, 
  Pygame to do the animations (from jpg) and sounds (wav or mp3), 
  Pyaudio to handle audio analysis,
  SOX to do audio effects (pitch, etc)

The mouth position (and thus which jpg to show) is determined by the currently playing audio via chunk amplitude.

