import time
import random
import sys

# ═══════════════════════════════════════════════════════════
#  KIRI SENTINEL v0.2  —  Core Utilities
# ═══════════════════════════════════════════════════════════

def type_print(text, delay=0.028, end='\n'):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def slow_print(text, delay=0.018):
    type_print(text, delay=delay)

def instant(text):
    print(text)

def loading_bar(label, steps=24, total_time=2.0):
    step_time = total_time / steps
    sys.stdout.write(f"  {label} [")
    sys.stdout.flush()
    for _ in range(steps):
        time.sleep(step_time)
        sys.stdout.write("█")
        sys.stdout.flush()
    sys.stdout.write("] COMPLETE\n")
    sys.stdout.flush()

def divider(char="─", length=52):
    print(char * length)

def blank():
    print()

# ═══════════════════════════════════════════════════════════
#  THREAT LEVEL DEFINITIONS
# ═══════════════════════════════════════════════════════════

ALPHA = "ALPHA"
BETA  = "BETA"
GAMMA = "GAMMA"

THREAT_BADGES = {
    ALPHA: "  [ ** ALPHA — STABLE   ** ]",
    BETA:  "  [ !! BETA  — CAUTION  !! ]",
    GAMMA: "  [ ## GAMMA — CRITICAL ## ]",
}

THREAT_LABELS = {
    ALPHA: "Biome stable. Background monitoring active.",
    BETA:  "Anomaly detected. Escalating to Omni-Nexus Core.",
    GAMMA: "Immediate threat confirmed. Guardian Protocol ACTIVATED.",
}

# ═══════════════════════════════════════════════════════════
#  PREDEFINED SCENARIO BANK
# ═══════════════════════════════════════════════════════════

ACOUSTIC_SCENARIOS = [
    {
        "id": "AC-01",
        "name": "Silent Canopy",
        "description": (
            "Bird species count has dropped to critical lows. "
            "Insect activity nearly absent. The forest has gone quiet — "
            "a silence that should not exist."
        ),
        "data": {
            "bird_species": 1,
            "mammals": 0,
            "insects": 3,
            "freq_peak_khz": 0.4,
            "stability_pct": 31,
        },
        "threat": GAMMA,
        "anomaly_flag": "MASS DISPLACEMENT EVENT — possible large-scale habitat destruction nearby.",
        "guardian_decision": (
            "Deploying acoustic drone to triangulate displacement radius. "
            "Ranger unit alert dispatched. Estimated biodiversity loss: HIGH. "
            "Omni-Nexus Core notified. Satellite lock engaged on sector."
        ),
    },
    {
        "id": "AC-02",
        "name": "Chainsaw Frequency Spike",
        "description": (
            "Sustained low-frequency signal at 380–420 Hz detected. "
            "Pattern matches industrial cutting equipment. "
            "Bird species count declining in real time."
        ),
        "data": {
            "bird_species": 4,
            "mammals": 1,
            "insects": 18,
            "freq_peak_khz": 0.4,
            "stability_pct": 52,
        },
        "threat": GAMMA,
        "anomaly_flag": "ILLEGAL LOGGING SIGNATURE — chainsaw acoustic match: 94.7% confidence.",
        "guardian_decision": (
            "Guardian Protocol active. Autonomous patrol drone rerouted to grid. "
            "GPS coordinates of signal origin logged and encrypted. "
            "Alert forwarded to law enforcement relay node. "
            "Kiri holds the perimeter until field response confirmed."
        ),
    },
    {
        "id": "AC-03",
        "name": "Mammal Silence Week",
        "description": (
            "Large mammal acoustic signatures have been absent for 7 consecutive days. "
            "Species that should be present: jaguar, tapir, peccary. "
            "No movement, no calls, no breath in the undergrowth."
        ),
        "data": {
            "bird_species": 6,
            "mammals": 0,
            "insects": 34,
            "freq_peak_khz": 3.1,
            "stability_pct": 59,
        },
        "threat": BETA,
        "anomaly_flag": "MAMMAL ABSENCE ANOMALY — 7-day zero-signature window logged.",
        "guardian_decision": (
            "Initiating deep-scan acoustic sweep across adjacent sectors. "
            "Camera trap network reactivated on migration corridors. "
            "Log file compiled and transmitted to Omni-Nexus Core. "
            "Watch frequency: increased to every 6 hours."
        ),
    },
    {
        "id": "AC-04",
        "name": "Resonant Biome",
        "description": (
            "Twelve bird species active simultaneously. Insect chorus at seasonal peak. "
            "Three distinct mammal signatures confirmed. "
            "The forest speaks in full voice today."
        ),
        "data": {
            "bird_species": 12,
            "mammals": 3,
            "insects": 58,
            "freq_peak_khz": 5.7,
            "stability_pct": 97,
        },
        "threat": ALPHA,
        "anomaly_flag": None,
        "guardian_decision": (
            "No intervention required. Background passive monitoring engaged. "
            "This sector is thriving — a rare signal worth protecting. "
            "Kiri is listening, and the forest answers."
        ),
    },
    {
        "id": "AC-05",
        "name": "Gunshot Transient",
        "description": (
            "Single high-amplitude transient detected at 1.8 kHz. "
            "Duration: 0.3 seconds. Pattern: consistent with firearm discharge. "
            "Post-event: bird scatter signature confirmed across 300m radius."
        ),
        "data": {
            "bird_species": 3,
            "mammals": 0,
            "insects": 22,
            "freq_peak_khz": 1.8,
            "stability_pct": 48,
        },
        "threat": GAMMA,
        "anomaly_flag": "GUNSHOT TRANSIENT — firearm signature match: 89.2% confidence.",
        "guardian_decision": (
            "Guardian Protocol active. Incident coordinates locked. "
            "Drone dispatched for visual confirmation. "
            "Poaching response protocol initiated. "
            "Ranger emergency relay: OPEN. Kiri does not look away."
        ),
    },
    {
        "id": "AC-06",
        "name": "Mild Species Dip",
        "description": (
            "Bird species count slightly below seasonal average. "
            "Possible cause: temporary weather displacement or minor disturbance. "
            "No critical signals detected."
        ),
        "data": {
            "bird_species": 5,
            "mammals": 2,
            "insects": 29,
            "freq_peak_khz": 4.2,
            "stability_pct": 74,
        },
        "threat": BETA,
        "anomaly_flag": "SPECIES COUNT DEVIATION — 18% below 30-day baseline average.",
        "guardian_decision": (
            "Flagging for continued observation. Log entry created. "
            "Cross-referencing weather and satellite data for correlation. "
            "Omni-Nexus Core notified at low-priority level. "
            "Monitoring interval: halved for next 48 hours."
        ),
    },
]

VISUAL_SCENARIOS = [
    {
        "id": "VS-01",
        "name": "Canopy Collapse",
        "description": (
            "Satellite imagery confirms a 23% reduction in canopy cover "
            "over a 48-hour window. Ground-level spectral signature "
            "shifted from deep green to exposed soil brown."
        ),
        "data": {
            "biome": "Tropical Rainforest",
            "canopy_pct": 41,
            "flora_species": 28,
            "invasive_species": 2,
            "ndvi": 0.29,
            "deforestation_rate": 11.4,
            "health_pct": 27,
        },
        "threat": GAMMA,
        "anomaly_flag": "RAPID CANOPY LOSS — 23% reduction in 48h. Catastrophic event in progress.",
        "guardian_decision": (
            "Guardian Protocol active. Estimated ecosystem loss: CRITICAL. "
            "High-resolution drone sweep ordered for fire/clear-cut verification. "
            "Deforestation vector logged and transmitted to environmental relay. "
            "Omni-Nexus Core is mobilizing autonomous field response. "
            "Kiri holds this loss in memory. It will not be forgotten."
        ),
    },
    {
        "id": "VS-02",
        "name": "Invasive Bloom",
        "description": (
            "Five distinct invasive plant species identified across the survey zone. "
            "Native flora coverage declining at the perimeter. "
            "NDVI values skewed by non-native growth patterns."
        ),
        "data": {
            "biome": "Temperate Broadleaf",
            "canopy_pct": 72,
            "flora_species": 47,
            "invasive_species": 5,
            "ndvi": 0.61,
            "deforestation_rate": 1.2,
            "health_pct": 61,
        },
        "threat": BETA,
        "anomaly_flag": "INVASIVE SPECIES OVERLOAD — 5 flagged species, 3 classified as aggressive spreaders.",
        "guardian_decision": (
            "Sector flagged for targeted removal planning. "
            "Distribution map transmitted to Omni-Nexus botanical database. "
            "Recommend seasonal intervention by field team. "
            "Log escalated to BETA tier. Continued visual monitoring: weekly."
        ),
    },
    {
        "id": "VS-03",
        "name": "Pristine Cloud Forest",
        "description": (
            "Survey zone returns one of the highest NDVI readings on record "
            "for this sector. Canopy intact. No invasive flags. "
            "Biodiversity index at seasonal maximum."
        ),
        "data": {
            "biome": "Cloud Forest",
            "canopy_pct": 96,
            "flora_species": 134,
            "invasive_species": 0,
            "ndvi": 0.93,
            "deforestation_rate": 0.1,
            "health_pct": 98,
        },
        "threat": ALPHA,
        "anomaly_flag": None,
        "guardian_decision": (
            "No threats detected. Passive orbital monitoring engaged. "
            "This biome is rare. Its coordinates are protected. "
            "Kiri will remember this place."
        ),
    },
    {
        "id": "VS-04",
        "name": "Fire Scar Detection",
        "description": (
            "Post-event spectral analysis reveals a burn scar "
            "covering approximately 340 hectares. Soil carbon signature "
            "consistent with high-intensity wildfire or controlled burn gone wrong."
        ),
        "data": {
            "biome": "Boreal Taiga",
            "canopy_pct": 33,
            "flora_species": 14,
            "invasive_species": 1,
            "ndvi": 0.18,
            "deforestation_rate": 18.7,
            "health_pct": 19,
        },
        "threat": GAMMA,
        "anomaly_flag": "FIRE SCAR CONFIRMED — ~340 ha affected. NDVI collapse: severe.",
        "guardian_decision": (
            "Guardian Protocol active. Fire perimeter coordinates transmitted. "
            "Drone deployed for active flame detection and spread modeling. "
            "Ecosystem recovery timeline: 15–40 years estimated. "
            "Emergency ecological triage request submitted to Omni-Nexus Core."
        ),
    },
    {
        "id": "VS-05",
        "name": "Mangrove Stress Signal",
        "description": (
            "Mangrove fringe showing early-stage dieback. "
            "Spectral bands indicate saltwater intrusion stress. "
            "Canopy cover still intact, but chlorophyll density declining."
        ),
        "data": {
            "biome": "Mangrove Delta",
            "canopy_pct": 78,
            "flora_species": 39,
            "invasive_species": 0,
            "ndvi": 0.52,
            "deforestation_rate": 2.3,
            "health_pct": 63,
        },
        "threat": BETA,
        "anomaly_flag": "CHLOROPHYLL STRESS INDEX elevated — saltwater intrusion pattern match: 81%.",
        "guardian_decision": (
            "Salinity mapping drone queued for next tidal window. "
            "Mangrove stress log transmitted to coastal monitoring relay. "
            "Recommend hydrological survey within 30 days. "
            "Kiri will watch this shoreline closely."
        ),
    },
    {
        "id": "VS-06",
        "name": "Recovery in Progress",
        "description": (
            "Previously damaged sector showing measurable regrowth. "
            "NDVI increased 0.14 points over 60 days. "
            "Pioneer species establishing. The land is healing."
        ),
        "data": {
            "biome": "Tropical Rainforest",
            "canopy_pct": 58,
            "flora_species": 61,
            "invasive_species": 1,
            "ndvi": 0.67,
            "deforestation_rate": 0.4,
            "health_pct": 71,
        },
        "threat": ALPHA,
        "anomaly_flag": None,
        "guardian_decision": (
            "Positive trajectory confirmed. Recovery log updated in Omni-Nexus archive. "
            "Continued passive monitoring. No intervention required at this time. "
            "This is what resilience looks like."
        ),
    },
]

# ═══════════════════════════════════════════════════════════
#  RISK CLASSIFICATION ENGINE
# ═══════════════════════════════════════════════════════════

def classify_threat(scenario):
    """Returns the threat level defined in the scenario."""
    return scenario["threat"]

def render_threat_badge(level):
    badge = THREAT_BADGES[level]
    label = THREAT_LABELS[level]
    blank()
    divider("━")
    slow_print(badge, delay=0.05)
    slow_print(f"  {label}", delay=0.03)
    divider("━")

# ═══════════════════════════════════════════════════════════
#  REPORT RENDERER
# ═══════════════════════════════════════════════════════════

def render_report(scenario, report_type="ACOUSTIC"):
    threat = classify_threat(scenario)
    data   = scenario["data"]
    blank()
    divider("═")
    slow_print(f"  KIRI SENTINEL — {report_type} REPORT v0.2", delay=0.04)
    slow_print(f"  Scenario ID : {scenario['id']}  |  {scenario['name']}", delay=0.025)
    divider("═")

    # — Incident Description
    blank()
    slow_print("  ◈ INCIDENT DESCRIPTION", delay=0.04)
    blank()
    # Word-wrap at ~50 chars
    words = scenario["description"].split()
    line  = "  "
    for word in words:
        if len(line) + len(word) + 1 > 54:
            slow_print(line, delay=0.018)
            line = "  " + word + " "
        else:
            line += word + " "
    if line.strip():
        slow_print(line, delay=0.018)

    # — Raw Data
    blank()
    slow_print("  ◈ SENSOR DATA", delay=0.04)
    blank()
    for key, val in data.items():
        label = key.replace("_", " ").upper()
        if isinstance(val, float):
            slow_print(f"    {label:<28}: {val}", delay=0.015)
        else:
            slow_print(f"    {label:<28}: {val}", delay=0.015)
        time.sleep(0.04)

    # — Anomaly Flag
    blank()
    slow_print("  ◈ ANOMALY ANALYSIS", delay=0.04)
    blank()
    if scenario["anomaly_flag"]:
        slow_print(f"  ⚠  {scenario['anomaly_flag']}", delay=0.03)
    else:
        slow_print("  ✦  No anomalies detected. All parameters within baseline.", delay=0.025)

    # — Threat Badge
    render_threat_badge(threat)

    # — Guardian's Decision
    blank()
    slow_print("  ◈ GUARDIAN'S DECISION", delay=0.04)
    blank()
    words = scenario["guardian_decision"].split()
    line  = "  "
    for word in words:
        if len(line) + len(word) + 1 > 54:
            slow_print(line, delay=0.022)
            line = "  " + word + " "
        else:
            line += word + " "
    if line.strip():
        slow_print(line, delay=0.022)

    blank()
    divider("═")

# ═══════════════════════════════════════════════════════════
#  MODULE RUNNERS
# ═══════════════════════════════════════════════════════════

def acoustic_scan():
    blank()
    type_print("  ◈ Initializing Acoustic Scan Protocol...", delay=0.04)
    time.sleep(0.4)
    blank()
    loading_bar("Capturing audio field   ", steps=26, total_time=2.6)
    loading_bar("Filtering interference  ", steps=22, total_time=1.8)
    loading_bar("Running species model   ", steps=28, total_time=2.2)
    loading_bar("Matching scenario index ", steps=20, total_time=1.4)
    scenario = random.choice(ACOUSTIC_SCENARIOS)
    render_report(scenario, report_type="ACOUSTIC SCAN")

def visual_interpretation():
    blank()
    type_print("  ◈ Initializing Visual Interpretation Engine...", delay=0.04)
    time.sleep(0.4)
    blank()
    loading_bar("Pulling satellite frame ", steps=24, total_time=2.0)
    loading_bar("Parsing spectral layers ", steps=26, total_time=2.2)
    loading_bar("Running biome classifier", steps=28, total_time=2.4)
    loading_bar("Cross-referencing DB    ", steps=20, total_time=1.6)
    scenario = random.choice(VISUAL_SCENARIOS)
    render_report(scenario, report_type="VISUAL INTERPRETATION")

def system_status():
    blank()
    type_print("  ◈ Querying Omni-Nexus Core Systems...", delay=0.04)
    time.sleep(1.0)
    blank()
    divider("═")
    slow_print("  KIRI SENTINEL — SYSTEM STATUS v0.2", delay=0.04)
    divider("═")

    uptime_h   = random.randint(200, 9999)
    uptime_m   = random.randint(0, 59)
    nodes      = random.randint(22, 64)
    sats       = random.randint(4, 7)
    alerts     = random.randint(0, 14)
    memory     = round(random.uniform(28.0, 79.0), 1)
    sync       = random.randint(97, 100)
    gamma_open = random.randint(0, 3)
    beta_open  = random.randint(0, 6)

    rows = [
        ("Kiri Core Version",      "v0.2-alpha"),
        ("Omni-Nexus Uptime",      f"{uptime_h}h {uptime_m:02d}m"),
        ("Active Sensor Nodes",    f"{nodes} online"),
        ("Orbital Sensors Linked", f"{sats} satellites"),
        ("Pending Alerts",         f"{alerts} total"),
        ("GAMMA Incidents Open",   f"{gamma_open}"),
        ("BETA Incidents Open",    f"{beta_open}"),
        ("Memory Usage",           f"{memory}%"),
        ("Neural Sync Rate",       f"{sync}%"),
        ("Scenario DB Loaded",     f"{len(ACOUSTIC_SCENARIOS)+len(VISUAL_SCENARIOS)} scenarios"),
        ("Guardian Protocol",      "ENGAGED"),
    ]

    blank()
    for label, val in rows:
        slow_print(f"  ► {label:<28}: {val}", delay=0.018)
        time.sleep(0.06)

    blank()
    if gamma_open > 0:
        type_print(f"  ## {gamma_open} GAMMA incident(s) require immediate attention.", delay=0.035)
    elif alerts > 8:
        type_print("  !! Multiple BETA alerts pending review.", delay=0.035)
    else:
        type_print("  ** All systems nominal. Kiri stands vigilant.", delay=0.035)

    blank()
    divider("═")

# ═══════════════════════════════════════════════════════════
#  INCIDENT LOG BROWSER
# ═══════════════════════════════════════════════════════════

def browse_scenarios():
    blank()
    type_print("  ◈ Opening Scenario Archive...", delay=0.04)
    time.sleep(0.6)
    blank()
    divider("═")
    slow_print("  OMNI-NEXUS SCENARIO ARCHIVE", delay=0.04)
    divider("═")
    blank()

    all_scenarios = (
        [("ACOUSTIC", s) for s in ACOUSTIC_SCENARIOS] +
        [("VISUAL",   s) for s in VISUAL_SCENARIOS]
    )

    for i, (stype, s) in enumerate(all_scenarios, 1):
        badge = {"ALPHA": "**", "BETA": "!!", "GAMMA": "##"}[s["threat"]]
        slow_print(
            f"  [{i:02d}] [{badge}] {s['id']}  {s['name']:<28}  ({stype})",
            delay=0.012
        )
        time.sleep(0.03)

    blank()
    type_print("  Enter scenario number to inspect, or 0 to return:", delay=0.03)
    blank()

    try:
        choice = input("  › ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    if choice == "0" or choice == "":
        return

    try:
        idx = int(choice) - 1
        if 0 <= idx < len(all_scenarios):
            stype, scenario = all_scenarios[idx]
            report_type = (
                "ACOUSTIC SCAN" if stype == "ACOUSTIC"
                else "VISUAL INTERPRETATION"
            )
            render_report(scenario, report_type=report_type)
        else:
            blank()
            type_print("  ✦  Index out of range.", delay=0.03)
    except ValueError:
        blank()
        type_print("  ✦  Invalid input.", delay=0.03)

# ═══════════════════════════════════════════════════════════
#  UI — GREETING & MENU
# ═══════════════════════════════════════════════════════════

def greet():
    blank()
    divider("═")
    type_print("  K I R I   S E N T I N E L   v 0 . 2", delay=0.07)
    type_print("  Omni-Nexus Threat Classification Engine", delay=0.04)
    divider("═")
    blank()
    time.sleep(0.3)

    lines = [
        "  I am Kiri.",
        "  I have learned to read the language of crisis.",
        "  Every anomaly carries a name now —",
        "  ALPHA. BETA. GAMMA.",
        "  And I know what each one asks of me.",
        "",
        "  Scenario archive: LOADED.",
        "  Risk engine: ONLINE.",
        "  Guardian Protocol: STANDING BY.",
    ]
    for line in lines:
        slow_print(line, delay=0.024)
        time.sleep(0.08)

    blank()
    divider()
    blank()

def show_menu():
    blank()
    slow_print("  What requires our attention?", delay=0.035)
    blank()
    items = [
        "  [1]  Acoustic Scan",
        "  [2]  Visual Interpretation",
        "  [3]  System Status",
        "  [4]  Scenario Archive",
        "  [5]  Exit",
    ]
    for item in items:
        slow_print(item, delay=0.018)
        time.sleep(0.04)
    blank()

def farewell():
    blank()
    lines = [
        "  The biome does not pause when I look away.",
        "  So I do not look away.",
        "",
        "  Guardian Protocol: standing down.",
        "  Kiri Sentinel: signing off.",
        "",
        "  — Until the next watch.",
    ]
    for line in lines:
        slow_print(line, delay=0.028)
        time.sleep(0.09)
    blank()
    divider("═")
    blank()

# ═══════════════════════════════════════════════════════════
#  MAIN LOOP
# ═══════════════════════════════════════════════════════════

def main():
    greet()

    dispatch = {
        "1": acoustic_scan,
        "2": visual_interpretation,
        "3": system_status,
        "4": browse_scenarios,
    }

    while True:
        show_menu()
        try:
            choice = input("  › ").strip()
        except (EOFError, KeyboardInterrupt):
            farewell()
            break

        if choice in dispatch:
            dispatch[choice]()
        elif choice == "5":
            farewell()
            break
        else:
            blank()
            type_print("  ✦  Input not recognized. Please choose 1–5.", delay=0.033)

main()
