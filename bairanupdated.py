import time
import threading
import pygame

def play_music():
    pygame.mixer.init()
    pygame.mixer.music.load("song.mp3")
    pygame.mixer.music.play()

def heart_intro():
    start_time = time.time()
    while time.time() - start_time < 7:
        print("❤️ ", end='', flush=True)
        time.sleep(0.2)
    print("\n")

def print_lyrics():
    time.sleep(7)

    lyrics = [
        ("Haa Manne sambh-sambh rakhe tere jhanjhara ke jode", "✨"),
        ("Meri gail ro-ro ye bhi chhori bawle se hore", "💧"),
        ("Manne aaye jaave khyaal tere khaye jaave khyaal tere", "💭"),
        ("Jeene koni deti haye bairi tanhayi manne", "🏚️"),
        ("Geeta mein gayi kade chhaati ke lagayi manne", "📖"),
        ("Jad bhi gaya re teri yaad khadi payi manne", "⏳"),
        ("Sambh sambh rakhi bahut chhaati ke lagayi manne", "🫂"),
        ("Jad bhi gaya re teri yaad khadi payi manne", "❤️"),
        ("Created with ❤️ by Ritesh ", "🌟")
    ]

    delays = [0.5, 0.8, 1, 1.2, 1.1, 1, 1, 0.9, 1]

    print("\n--- Starting Lyrics ---\n")

    for i, (line, emoji) in enumerate(lyrics):
        for char in line:
            print(char, end='', flush=True)
            time.sleep(0.05)
        print(f" {emoji}")
        time.sleep(delays[i])

    time.sleep(5)
    pygame.mixer.music.stop()

if __name__ == "__main__":
    pygame.init()

    music_thread = threading.Thread(target=play_music)
    heart_thread = threading.Thread(target=heart_intro)
    lyrics_thread = threading.Thread(target=print_lyrics)

    music_thread.start()
    heart_thread.start()
    lyrics_thread.start()