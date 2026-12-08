import board
import audiopwmio
import audiocore
import time

path = "lib/"
# Open the PCM audio file
with open(path + "battle-beat-explosion_174bpm_C_minor.wav", "rb") as f:
    pcm_data = f.read()

# Set up the PWM audio output
audio_pwm = audiopwmio.PWMAudioOut(board.GP14)

# Set up the audio playback
wave = audiocore.WaveFile(pcm_data)

# Main loop
while True:
    # Play the audio file
    audio_pwm.play(wave)
    # Wait for the playback to finish
    while audio_pwm.playing:
        pass
    # Wait for a moment before playing again (optional)
    time.sleep(0.5)
