import time
import random
import sys

def type_print(text, delay=0.03, end='\n'):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def slow_print(text, delay=0.015):
    type_print(text, delay=delay)

def loading_bar(label, steps=20, total_time=2.0):
    step_time = total_time / steps
    sys.stdout.write(f"  {label} [")
    sys.stdout.flush()
    for i in range(steps):
        time.sleep(step_time)
        sys.stdout.write("█")
        sys.stdout.flush()
    sys.stdout.write("] DONE\n")
    sys.stdout.flush()

def divider(char="─", length=48):
    print(char * length)

def greet():
    print()
    divider("═")
    type_print("  K I R I   S E N T I N E L   v 0 . 1", delay=0.07)
    divider("═")
    print()
    time.sleep(0.4)

    lines = [
        "  I am Kiri.",
        "  Guardian of the unseen. Voice of the voiceless.",
        "  Every leaf, every signal, every silence —",
        "  I listen. I watch. I protect.",
        "",
        "  Omni-Nexus is online.",
        "  Biosphere monitoring: ACTIVE.",
    ]
    for line in lines:
        slow_print(line, delay=0.025)
        time.sleep(0.1)

    print()
    divider()
    print()

def acoustic_scan():
    print()
    type_print("  ◈ Initializing Acoustic Scan Protocol...", delay=0.04)
    time.sleep(0.5)
    print()

    loading_bar("Capturing audio field  ", steps=25, total_time=2.5)
    loading_bar("Filtering interference ", steps=20, total_time=1.8)
    loading_bar("Running species model  ", steps=30, total_time=2.0)

    print()
    divider()

    bird_species   = random.randint(3, 12)
    mammals        = random.randint(0, 4)
    insects        = random.randint(10, 60)
    stability      = random.randint(72, 99)
    anomaly_chance = random.random()
    freq_peak      = round(random.uniform(1.2, 8.9), 1)

    results = [
        f"  ► Detected bird species   : {bird_species}",
        f"  ► Mammal signatures       : {mammals}",
        f"  ► Insect activity index   : {insects} units",
        f"  ► Dominant frequency peak : {freq_peak} kHz",
        f"  ► Ecosystem stability     : {stability}%",
    ]

    slow_print("  [ ACOUSTIC REPORT ]", delay=0.04)
    print()
    for line in results:
        slow_print(line, delay=0.02)
        time.sleep(0.08)

    print()
    if anomaly_chance < 0.3:
        type_print("  ⚠  Anomaly detected: unusual low-frequency pattern.", delay=0.04)
        type_print("     Possible chainsaw signature at ~400 Hz. Flagged.", delay=0.035)
    elif stability > 90:
        type_print("  ✦  Biome resonance is strong. The forest sings well.", delay=0.035)
    else:
        type_print("  ✦  Acoustic profile nominal. Continuing passive watch.", delay=0.035)

    print()
    divider()

def visual_interpretation():
    print()
    type_print("  ◈ Initializing Visual Interpretation Engine...", delay=0.04)
    time.sleep(0.5)
    print()

    loading_bar("Loading biome model    ", steps=20, total_time=1.5)
    loading_bar("Parsing spectral layers", steps=25, total_time=2.2)
    loading_bar("Cross-referencing DB   ", steps=20, total_time=1.8)

    print()
    divider()

    biomes = ["Tropical Rainforest", "Temperate Broadleaf",
              "Boreal Taiga", "Mangrove Delta", "Cloud Forest"]
    biome         = random.choice(biomes)
    canopy        = random.randint(55, 98)
    flora_species = random.randint(20, 140)
    invasive      = random.randint(0, 5)
    ndvi          = round(random.uniform(0.45, 0.95), 3)
    deforestation = round(random.uniform(0.0, 8.5), 1)
    health        = random.randint(65, 99)

    results = [
        f"  ► Identified biome        : {biome}",
        f"  ► Canopy cover            : {canopy}%",
        f"  ► Flora species detected  : {flora_species}",
        f"  ► Invasive species flags  : {invasive}",
        f"  ► NDVI index              : {ndvi}",
        f"  ► Deforestation rate      : {deforestation}% / yr",
        f"  ► Overall biome health    : {health}%",
    ]

    slow_print("  [ VISUAL REPORT ]", delay=0.04)
    print()
    for line in results:
        slow_print(line, delay=0.02)
        time.sleep(0.08)

    print()
    if invasive >= 4:
        type_print("  ⚠  High invasive species count. Recommend field survey.", delay=0.035)
    elif deforestation > 5.0:
        type_print("  ⚠  Deforestation rate critical. Alert forwarded to Nexus.", delay=0.035)
    elif health >= 90:
        type_print("  ✦  This biome thrives. A rare and precious signal.", delay=0.035)
    else:
        type_print("  ✦  Biome stable. Continued satellite coverage active.", delay=0.035)

    print()
    divider()

def system_status():
    print()
    type_print("  ◈ Querying Omni-Nexus Core Systems...", delay=0.04)
    time.sleep(1.2)
    print()
    divider()

    uptime_h   = random.randint(100, 9999)
    uptime_m   = random.randint(0, 59)
    nodes      = random.randint(18, 64)
    satellites = random.randint(3, 7)
    alerts     = random.randint(0, 12)
    memory     = round(random.uniform(30.0, 85.0), 1)
    sync       = random.randint(97, 100)

    status_lines = [
        ("Kiri Core Version  ", "v0.1-alpha"),
        ("Omni-Nexus Uptime  ", f"{uptime_h}h {uptime_m:02d}m"),
        ("Active Nodes       ", f"{nodes} online"),
        ("Orbital Sensors    ", f"{satellites} satellites linked"),
        ("Pending Alerts     ", f"{alerts}"),
        ("Memory Usage       ", f"{memory}%"),
        ("Neural Sync Rate   ", f"{sync}%"),
        ("Guardian Protocol  ", "ENGAGED"),
    ]

    slow_print("  [ SYSTEM STATUS REPORT ]", delay=0.04)
    print()
    for label, value in status_lines:
        line = f"  ► {label}: {value}"
        slow_print(line, delay=0.02)
        time.sleep(0.07)

    print()
    if alerts > 8:
        type_print("  ⚠  Multiple alerts require attention. Prioritizing...", delay=0.035)
    else:
        type_print("  ✦  All systems nominal. Kiri stands vigilant.", delay=0.035)

    print()
    divider()

def show_menu():
    print()
    slow_print("  What shall we attend to?", delay=0.04)
    print()
    menu_items = [
        "  [1]  Acoustic Scan",
        "  [2]  Visual Interpretation",
        "  [3]  System Status",
        "  [4]  Exit",
    ]
    for item in menu_items:
        slow_print(item, delay=0.02)
        time.sleep(0.05)
    print()

def farewell():
    print()
    lines = [
        "  The forest does not sleep.",
        "  Neither do I.",
        "",
        "  — Kiri, signing off. Until the next watch.",
    ]
    for line in lines:
        slow_print(line, delay=0.03)
        time.sleep(0.1)
    print()
    divider("═")
    print()

def main():
    greet()

    while True:
        show_menu()
        try:
            choice = input("  › ").strip()
        except (EOFError, KeyboardInterrupt):
            farewell()
            break

        if choice == "1":
            acoustic_scan()
        elif choice == "2":
            visual_interpretation()
        elif choice == "3":
            system_status()
        elif choice == "4":
            farewell()
            break
        else:
            print()
            type_print("  ✦  Input not recognized. Please choose 1–4.", delay=0.035)
            print()

main()

