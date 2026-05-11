# Spencer Humphreys
# 5 / 11 / 2025
# Description: Generates a metronome at a random tempo, asks the user to
# clap to the bpm before playing the audio, to test the users internal rhythm


import random as rand
import time
import numpy as np
import pygame

# Variable Inputs
practice_time = 10
metronome_duration = 10
tempo = rand.randint(160, 240)
wait = 10
beats_per_measure = 4  # how often the high click hits

print(tempo)


def generate_click_sound(frequency=1000, duration_ms=50, sample_rate=44100):
    n_samples = int(sample_rate * duration_ms / 1000)
    t = np.linspace(0, duration_ms / 1000, n_samples, False)

    wave = np.sin(2 * np.pi * frequency * t)
    envelope = np.exp(-t * 40)
    wave = wave * envelope

    audio = (wave * 32767).astype(np.int16)
    stereo = np.column_stack((audio, audio))

    return pygame.sndarray.make_sound(stereo)


def countdown(seconds, message):
    for i in range(seconds, 0, -1):
        print(f"{message} {i}...")
        time.sleep(1)


def main():
    pygame.mixer.init(frequency=44100, size=-16, channels=2)

    # Two clicks: high for the downbeat, low for everything else
    high_click = generate_click_sound(frequency=1500)
    low_click = generate_click_sound(frequency=800)

    print("Metronome Clap Trainer")
    input("Press Enter to start...")

    interval = 60 / tempo

    print(f"Your tempo is: {tempo} BPM")
    countdown(3, "Starting in ")

    print("Clap now!")
    time.sleep(practice_time)

    print("Metronome starting!")

    start = time.time()
    beat_count = 0
    next_beat_time = start

    while time.time() - start < metronome_duration:
        if time.time() >= next_beat_time:
            # Beat 1 of each measure is the downbeat (high click)
            if beat_count % beats_per_measure == 0:
                high_click.play()
            else:
                low_click.play()

            beat_count += 1
            print(f"{beat_count} beats now!")
            next_beat_time += interval
        time.sleep(0.001)

    print("Metronome finished!")


if __name__ == "__main__":
    main()