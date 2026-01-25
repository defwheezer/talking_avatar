# This example used the following OS:
# Raspberry Pi OS minimal apps
# Release date: July 4th 2024
# System: 64-bit
# Kernel version: 6.6
# Debian version: 12 (bookworm)
#Use a high speed sd card ('UHS Speed Class' or better)

# Install OS using Raspberry Pi Imager
# as always, run this first to get up to date
sudo apt-get update
sudo apt-get upgrade -y

# pygame virtual environment
sudo apt install virtualenv -y
cd home/pi/
virtualenv pygame

# Activate the venv
cd pygame
source bin/activate

#Installing Dependencies in Virtual Environment Python

#piper install
#check python version (need 3.11)
python -V

#get pip3
sudo apt-get install python3-pip -y
pip install --upgrade pip wheel

pip install pygame
pip install phonemizer
pip install piper-tts
pip install numpy
pip install scipy
pip install pyaudio
sudo apt install portaudio19-dev -y
#pip install audioop-lts
sudo apt-get install pulseaudio

# Pitch shift, etc- use sox
# optional - if you want support for mp3, flac and ogg files
# install the sox command line tool
# install pysox
pip install sox
sudo apt install sox libsox-fmt-all

# to convert mp3 to wav, normalize, etc
pip install pydub
sudo apt update
sudo apt install ffmpeg

#modules needed:
pip install RPi.GPIO
pip install gpiozero # for raspi5 gpio
pip install lgpio # for raspi5 gpio
pip install sounddevice
pip install soundfile
sudo apt install libsndfile1 -y
sudo apt-get install libportaudio2 -y
sudo apt-get install libasound2-dev -y
sudo apt install -y libportaudio2 portaudio19-dev espeak-ng
pip install --force-reinstall sounddevice

# NOTE: newer piper API uses voice.synthesize_wav in place of voice.synthesize

#downgrade onnxruntime
pip install onnxruntime==1.22.1

#download voices:
cd ~/pygame/lib/python3.11/site-packages/piper/
cd /home/pi/pipertts/lib/python3.11/site-packages/piper/

wget https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/joe/medium/en_US-hfc_male-medium.onnx
wget https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/en/en_US/joe/medium/en_US-hfc_male-medium.onnx.json

#for playing wav files:
#put audio files in same dir as python program that plays them
#audio format 44100Hz, 16 bit
pip install soundfile
sudo apt-get install libsndfile1
pip install RPi.GPIO

#install audio mixer for control audio
pip install pyalsaaudio