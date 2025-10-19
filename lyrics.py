import time
import sys

def print_lyrics():
    lyrics = [
       ''' Ice cream khaungi
Kashmir jaaungi
Sholon mein bhadke jiya
Ha ha.. Ha ha..
Jalve karaaungi
Usko rijhaaungi
Jo hoga mera piya

Jo haal hai tera wahi haal hai mera
Yeh tune jaan-e-man kya kiya '''           
    ]

    # Delay *after* each line (pause time)
    line_delays = [0.5, 1.9, 2.5, 0.6, 0.4, 0.7, 0.7, 1.0]

    # Typing speed for each line (seconds per character)
    typing_speeds = [0.09, 0.05, 0.06, 2, 0.04, 0.07, 0.08, 0.09]

    print("\n🎵 Icecream - Lyrics 💫\n")
    time.sleep(1)

    for i, line in enumerate(lyrics):
        speed = typing_speeds[i]
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(speed)
        print()
        time.sleep(line_delays[i])

print_lyrics()
