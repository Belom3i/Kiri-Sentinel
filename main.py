# ═══════════════════════════════════════════════════════════════
# KIRI SENTINEL v0.3  —  Omni-Nexus Planetary Guardian Terminal
# main.py  —  Single-file, self-contained
# Compatible: PythonCodePad, Pyto, standard Python 3.7+
# ═══════════════════════════════════════════════════════════════

import time
import random
import sys
from datetime import datetime

# ───────────────────────────────────────────────────────────────
# SECTION 1 — TERMINAL OUTPUT ENGINE
# ───────────────────────────────────────────────────────────────

def tprint(text, delay=0.024, end='\n'):
    """Tactical print — character-by-character output."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def fprint(text, delay=0.013):
    """Fast data-readout print."""
    tprint(text, delay=delay)

def iprint(text):
    """Instant print — no delay."""
    print(text)

def blank(n=1):
    for _ in range(n):
        print()

def div(char='─', width=50):
    print(char * width)

def tdiv(char='─', width=50):
    """Typed divider."""
    tprint(char * width, delay=0.004)

def loading_bar(label, steps=20, duration=1.8):
    """Animated progress bar."""
    step_time = duration / steps
    sys.stdout.write(f"  {label} [")
    sys.stdout.flush()
    for _ in range(steps):
        time.sleep(step_time)
        sys.stdout.write("█")
        sys.stdout.flush()
    sys.stdout.write("] OK\n")
    sys.stdout.flush()

def wrap_print(text, indent="  ", width=52, delay=0.021):
    """Word-wrap a paragraph and tprint each line."""
    words = text.split()
    line = indent
    for word in words:
        if len(line) + len(word) + 1 > width:
            tprint(line, delay=delay)
            line = indent + word + " "
        else:
            line += word + " "
    if line.strip():
        tprint(line, delay=delay)

# ───────────────────────────────────────────────────────────────
# SECTION 2 — CONSTANTS & THREAT LEVELS
# ───────────────────────────────────────────────────────────────

VERSION = "0.3"
ALPHA   = "ALPHA"
BETA    = "BETA"
GAMMA   = "GAMMA"

THREAT_BADGE = {
    ALPHA: "[ ** ALPHA  STABLE   ** ]",
    BETA:  "[ !! BETA   CAUTION  !! ]",
    GAMMA: "[ ## GAMMA  CRITICAL ## ]",
}

THREAT_SUMMARY = {
    ALPHA: "Biome stable. Background monitoring active.",
    BETA:  "Anomaly confirmed. Escalating to Omni-Nexus Core.",
    GAMMA: "Immediate threat. Guardian Protocol ACTIVATED.",
}

THREAT_SYM = {ALPHA: "**", BETA: "!!", GAMMA: "##"}

# ───────────────────────────────────────────────────────────────
# SECTION 3 — DATA CLASSES
# ───────────────────────────────────────────────────────────────

class Scenario:
    """A pre-defined threat scenario with all associated metadata."""
    def __init__(self, sid, name, scan_type, description,
                 data, threat, anomaly_flag, guardian_decision,
                 biome_tags=None, recommended_echelons=None):
        self.sid                  = sid
        self.name                 = name
        self.scan_type            = scan_type
        self.description          = description
        self.data                 = data          # dict of sensor readings
        self.threat               = threat        # ALPHA / BETA / GAMMA
        self.anomaly_flag         = anomaly_flag  # str or None
        self.guardian_decision    = guardian_decision
        self.biome_tags           = biome_tags or []
        self.recommended_echelons = recommended_echelons or []

class GarageAsset:
    """A deployable hardware asset in the Guardian Garage."""
    def __init__(self, asset_id, name, echelon, biome_tags,
                 capability, responds_to, description):
        self.asset_id    = asset_id
        self.name        = name
        self.echelon     = echelon        # AIR / GROUND / AQUATIC / ORBITAL
        self.biome_tags  = biome_tags
        self.capability  = capability
        self.responds_to = responds_to    # list of threat levels
        self.description = description

class BiomeProfile:
    """A monitored biome with species, threats, and coverage data."""
    def __init__(self, name, region, area_km2, watch_status,
                 key_species, active_threats, asset_ids, kiri_note):
        self.name           = name
        self.region         = region
        self.area_km2       = area_km2
        self.watch_status   = watch_status
        self.key_species    = key_species
        self.active_threats = active_threats
        self.asset_ids      = asset_ids   # list of GarageAsset IDs
        self.kiri_note      = kiri_note

class SystemLog:
    """In-memory log of all terminal actions."""
    def __init__(self):
        self._entries = []

    def add(self, message: str):
        ts = datetime.now().strftime("%H:%M:%S")
        self._entries.append(f"[{ts}]  {message}")

    def show(self, limit=25):
        blank()
        div("═")
        tprint("  OMNI-NEXUS  SYSTEM LOG", delay=0.035)
        div("═")
        blank()
        if not self._entries:
            fprint("  No entries yet. Run a scan to populate the log.")
        else:
            shown = self._entries[-limit:]
            for entry in shown:
                fprint(f"  {entry}", delay=0.011)
                time.sleep(0.025)
        blank()
        div()

# ───────────────────────────────────────────────────────────────
# SECTION 4 — SCENARIO DATABASE
# ───────────────────────────────────────────────────────────────

ACOUSTIC_SCENARIOS = [
    Scenario(
        sid="AC-01", name="Silent Canopy", scan_type="ACOUSTIC",
        description=(
            "Bird species count has dropped to critical lows. "
            "Insect activity nearly absent. The forest has gone quiet — "
            "a silence that should not exist at this hour."
        ),
        data={
            "Bird Species Detected":  "1",
            "Mammal Signatures":      "0",
            "Insect Activity Index":  "3 units",
            "Dominant Frequency":     "0.4 kHz",
            "Ecosystem Stability":    "31%",
        },
        threat=GAMMA,
        anomaly_flag=(
            "MASS DISPLACEMENT EVENT — possible large-scale "
            "habitat destruction nearby."
        ),
        guardian_decision=(
            "Deploying acoustic drone to triangulate displacement radius. "
            "Ranger unit alert dispatched. Estimated biodiversity loss: HIGH. "
            "Satellite lock engaged on sector."
        ),
        biome_tags=["tropical_rainforest", "cloud_forest"],
        recommended_echelons=["AIR", "GROUND"],
    ),

    Scenario(
        sid="AC-02", name="Chainsaw Frequency Spike", scan_type="ACOUSTIC",
        description=(
            "Sustained low-frequency signal at 380–420 Hz detected. "
            "Pattern matches industrial cutting equipment. "
            "Bird count declining in real time."
        ),
        data={
            "Bird Species Detected":  "4",
            "Mammal Signatures":      "1",
            "Insect Activity Index":  "18 units",
            "Dominant Frequency":     "0.4 kHz",
            "Ecosystem Stability":    "52%",
        },
        threat=GAMMA,
        anomaly_flag=(
            "ILLEGAL LOGGING SIGNATURE — "
            "chainsaw acoustic match: 94.7% confidence."
        ),
        guardian_decision=(
            "Guardian Protocol active. Autonomous patrol drone rerouted. "
            "GPS origin logged and encrypted. "
            "Alert forwarded to law enforcement relay node."
        ),
        biome_tags=["tropical_rainforest", "temperate_broadleaf", "boreal_taiga"],
        recommended_echelons=["AIR", "GROUND"],
    ),

    Scenario(
        sid="AC-03", name="Mammal Silence — 7-Day Window", scan_type="ACOUSTIC",
        description=(
            "Large mammal acoustic signatures absent for 7 consecutive days. "
            "Expected species: jaguar, tapir, peccary. "
            "No movement. No calls. No breath in the undergrowth."
        ),
        data={
            "Bird Species Detected":  "6",
            "Mammal Signatures":      "0",
            "Insect Activity Index":  "34 units",
            "Dominant Frequency":     "3.1 kHz",
            "Ecosystem Stability":    "59%",
        },
        threat=BETA,
        anomaly_flag=(
            "MAMMAL ABSENCE ANOMALY — "
            "7-day zero-signature window logged."
        ),
        guardian_decision=(
            "Initiating deep-scan sweep across adjacent sectors. "
            "Camera trap network reactivated on migration corridors. "
            "Log compiled and transmitted to Omni-Nexus Core."
        ),
        biome_tags=["tropical_rainforest"],
        recommended_echelons=["GROUND", "AIR"],
    ),

    Scenario(
        sid="AC-04", name="Resonant Biome", scan_type="ACOUSTIC",
        description=(
            "Twelve bird species active simultaneously. "
            "Insect chorus at seasonal peak. "
            "Three mammal signatures confirmed. "
            "The forest speaks in full voice today."
        ),
        data={
            "Bird Species Detected":  "12",
            "Mammal Signatures":      "3",
            "Insect Activity Index":  "58 units",
            "Dominant Frequency":     "5.7 kHz",
            "Ecosystem Stability":    "97%",
        },
        threat=ALPHA,
        anomaly_flag=None,
        guardian_decision=(
            "No intervention required. Passive background monitoring engaged. "
            "This sector is thriving. Kiri is listening, "
            "and the forest answers."
        ),
        biome_tags=["tropical_rainforest", "cloud_forest", "mangrove_delta"],
        recommended_echelons=[],
    ),

    Scenario(
        sid="AC-05", name="Gunshot Transient", scan_type="ACOUSTIC",
        description=(
            "Single high-amplitude transient at 1.8 kHz. "
            "Duration: 0.3 seconds. Consistent with firearm discharge. "
            "Post-event: bird scatter confirmed across 300 m radius."
        ),
        data={
            "Bird Species Detected":  "3",
            "Mammal Signatures":      "0",
            "Insect Activity Index":  "22 units",
            "Dominant Frequency":     "1.8 kHz",
            "Ecosystem Stability":    "48%",
        },
        threat=GAMMA,
        anomaly_flag=(
            "GUNSHOT TRANSIENT — "
            "firearm signature match: 89.2% confidence."
        ),
        guardian_decision=(
            "Guardian Protocol active. Incident coordinates locked. "
            "Drone dispatched for visual confirmation. "
            "Poaching response protocol initiated. "
            "Kiri does not look away."
        ),
        biome_tags=["tropical_rainforest", "seychelles_archipelago"],
        recommended_echelons=["AIR", "GROUND"],
    ),

    Scenario(
        sid="AC-06", name="Mild Species Dip", scan_type="ACOUSTIC",
        description=(
            "Bird species count slightly below seasonal average. "
            "Possible cause: temporary weather displacement "
            "or minor disturbance. No critical signals."
        ),
        data={
            "Bird Species Detected":  "5",
            "Mammal Signatures":      "2",
            "Insect Activity Index":  "29 units",
            "Dominant Frequency":     "4.2 kHz",
            "Ecosystem Stability":    "74%",
        },
        threat=BETA,
        anomaly_flag=(
            "SPECIES COUNT DEVIATION — "
            "18% below 30-day baseline average."
        ),
        guardian_decision=(
            "Flagging for continued observation. Log entry created. "
            "Cross-referencing weather and satellite data. "
            "Omni-Nexus Core notified at low-priority level."
        ),
        biome_tags=["temperate_broadleaf", "cloud_forest"],
        recommended_echelons=["AIR"],
    ),
]

VISUAL_SCENARIOS = [
    Scenario(
        sid="VS-01", name="Canopy Collapse", scan_type="VISUAL",
        description=(
            "Satellite imagery confirms 23% canopy reduction over 48 hours. "
            "Ground spectral signature shifted from deep green "
            "to exposed soil."
        ),
        data={
            "Biome":               "Tropical Rainforest",
            "Canopy Cover":        "41%",
            "Flora Species":       "28",
            "Invasive Flags":      "2",
            "NDVI Index":          "0.29",
            "Deforestation Rate":  "11.4% / yr",
            "Biome Health":        "27%",
        },
        threat=GAMMA,
        anomaly_flag=(
            "RAPID CANOPY LOSS — 23% reduction in 48 h. "
            "Catastrophic event in progress."
        ),
        guardian_decision=(
            "Guardian Protocol active. Ecosystem loss: CRITICAL. "
            "High-resolution drone sweep ordered. "
            "Deforestation vector transmitted to Omni-Nexus."
        ),
        biome_tags=["tropical_rainforest"],
        recommended_echelons=["AIR", "ORBITAL"],
    ),

    Scenario(
        sid="VS-02", name="Invasive Species Bloom", scan_type="VISUAL",
        description=(
            "Five invasive plant species identified across the survey zone. "
            "Native flora coverage declining at the perimeter. "
            "NDVI skewed by non-native growth patterns."
        ),
        data={
            "Biome":               "Temperate Broadleaf",
            "Canopy Cover":        "72%",
            "Flora Species":       "47",
            "Invasive Flags":      "5",
            "NDVI Index":          "0.61",
            "Deforestation Rate":  "1.2% / yr",
            "Biome Health":        "61%",
        },
        threat=BETA,
        anomaly_flag=(
            "INVASIVE OVERLOAD — 5 flagged species, "
            "3 classified as aggressive spreaders."
        ),
        guardian_decision=(
            "Sector flagged for targeted removal planning. "
            "Distribution map transmitted to botanical database. "
            "Monitoring interval: halved for 48 hours."
        ),
        biome_tags=["temperate_broadleaf"],
        recommended_echelons=["GROUND", "AIR"],
    ),

    Scenario(
        sid="VS-03", name="Pristine Cloud Forest", scan_type="VISUAL",
        description=(
            "Survey zone returns one of the highest NDVI readings on record. "
            "Canopy intact. No invasive flags. "
            "Biodiversity index at seasonal maximum."
        ),
        data={
            "Biome":               "Cloud Forest",
            "Canopy Cover":        "96%",
            "Flora Species":       "134",
            "Invasive Flags":      "0",
            "NDVI Index":          "0.93",
            "Deforestation Rate":  "0.1% / yr",
            "Biome Health":        "98%",
        },
        threat=ALPHA,
        anomaly_flag=None,
        guardian_decision=(
            "No threats detected. Passive orbital monitoring engaged. "
            "This biome is rare. Its coordinates are protected. "
            "Kiri will remember this place."
        ),
        biome_tags=["cloud_forest"],
        recommended_echelons=[],
    ),

    Scenario(
        sid="VS-04", name="Fire Scar Detection", scan_type="VISUAL",
        description=(
            "Post-event spectral analysis reveals burn scar "
            "covering ~340 hectares. Soil carbon signature "
            "consistent with high-intensity wildfire."
        ),
        data={
            "Biome":               "Boreal Taiga",
            "Canopy Cover":        "33%",
            "Flora Species":       "14",
            "Invasive Flags":      "1",
            "NDVI Index":          "0.18",
            "Deforestation Rate":  "18.7% / yr",
            "Biome Health":        "19%",
        },
        threat=GAMMA,
        anomaly_flag=(
            "FIRE SCAR CONFIRMED — ~340 ha affected. "
            "NDVI collapse: severe."
        ),
        guardian_decision=(
            "Guardian Protocol active. Fire perimeter coordinates transmitted. "
            "Drone deployed for active flame detection. "
            "Recovery timeline: 15–40 years estimated."
        ),
        biome_tags=["boreal_taiga"],
        recommended_echelons=["AIR", "ORBITAL", "GROUND"],
    ),

    Scenario(
        sid="VS-05", name="Mangrove Stress Signal", scan_type="VISUAL",
        description=(
            "Mangrove fringe showing early-stage dieback. "
            "Spectral bands indicate saltwater intrusion. "
            "Canopy intact but chlorophyll density declining."
        ),
        data={
            "Biome":               "Mangrove Delta",
            "Canopy Cover":        "78%",
            "Flora Species":       "39",
            "Invasive Flags":      "0",
            "NDVI Index":          "0.52",
            "Deforestation Rate":  "2.3% / yr",
            "Biome Health":        "63%",
        },
        threat=BETA,
        anomaly_flag=(
            "CHLOROPHYLL STRESS ELEVATED — "
            "saltwater intrusion match: 81%."
        ),
        guardian_decision=(
            "Salinity mapping drone queued for next tidal window. "
            "Mangrove stress log transmitted to coastal relay. "
            "Recommend hydrological survey within 30 days."
        ),
        biome_tags=["mangrove_delta", "seychelles_archipelago"],
        recommended_echelons=["AQUATIC", "AIR"],
    ),

    Scenario(
        sid="VS-06", name="Seychelles Coral Bleaching", scan_type="VISUAL",
        description=(
            "Thermal anomaly in lagoon sector. "
            "Sea surface temperature +2.1°C above seasonal average. "
            "Early-stage bleaching confirmed across 18% of reef surface."
        ),
        data={
            "Biome":               "Seychelles Archipelago",
            "Reef Health Index":   "61%",
            "Coral Bleaching":     "18% of monitored reef",
            "SST Anomaly":         "+2.1 C above baseline",
            "NDVI (terrestrial)":  "0.78",
            "Biome Health":        "58%",
        },
        threat=BETA,
        anomaly_flag=(
            "CORAL THERMAL STRESS — bleaching event in progress. "
            "SST anomaly: +2.1 C."
        ),
        guardian_decision=(
            "Aquatic drone fleet rerouted to lagoon sector. "
            "Thermal monitoring buoys: activated. "
            "Reef restoration team notified via Omni-Nexus relay."
        ),
        biome_tags=["seychelles_archipelago"],
        recommended_echelons=["AQUATIC", "AIR"],
    ),
]

ALL_SCENARIOS = ACOUSTIC_SCENARIOS + VISUAL_SCENARIOS

# ───────────────────────────────────────────────────────────────
# SECTION 5 — GARAGE ASSETS DATABASE
# ───────────────────────────────────────────────────────────────

GARAGE_ASSETS = [
    # ── AIR ECHELON ────────────────────────────────────────────
    GarageAsset(
        asset_id="AIR-01",
        name="Sand-Fly Micro-Drone",
        echelon="AIR",
        biome_tags=[
            "tropical_rainforest", "temperate_broadleaf",
            "cloud_forest", "seychelles_archipelago", "mangrove_delta",
        ],
        capability="Nano recon. Canopy penetration. Acoustic + visual.",
        responds_to=[BETA, GAMMA],
        description=(
            "Ultra-lightweight autonomous drone. 12 cm wingspan. "
            "Directional microphone array and 4K micro-lens. "
            "Navigates dense canopy at 0.4 m/s. Silent rotors. "
            "Deployed as swarm of 8–24 units. "
            "Range: 4 km. Battery: 40 min."
        ),
    ),

    GarageAsset(
        asset_id="AIR-02",
        name="Harrier VTOL Sentinel",
        echelon="AIR",
        biome_tags=[
            "tropical_rainforest", "boreal_taiga", "temperate_broadleaf",
        ],
        capability="Long-range patrol. Thermal + hyperspectral imaging.",
        responds_to=[BETA, GAMMA],
        description=(
            "Mid-size vertical take-off/landing platform. "
            "Hyperspectral camera for real-time NDVI mapping. "
            "Thermal imaging for fire and body-heat detection. "
            "Wingspan: 1.8 m. Range: 120 km. Endurance: 6 hours."
        ),
    ),

    GarageAsset(
        asset_id="AIR-03",
        name="Storm-Petrel Oceanic UAV",
        echelon="AIR",
        biome_tags=["seychelles_archipelago", "mangrove_delta"],
        capability="Maritime patrol. Sea-surface thermal mapping.",
        responds_to=[BETA, GAMMA],
        description=(
            "Weather-hardened maritime UAV. Saltwater resistant. "
            "SST sensors and coral spectral analyzer. "
            "Skims ocean surface at 2 m altitude. "
            "Range: 200 km. Endurance: 8 hours. "
            "Auto-lands on buoy station network."
        ),
    ),

    GarageAsset(
        asset_id="AIR-04",
        name="Phantom Overwatch Glider",
        echelon="AIR",
        biome_tags=[
            "tropical_rainforest", "boreal_taiga",
            "cloud_forest", "temperate_broadleaf",
        ],
        capability="Silent high-altitude surveillance. Anti-poaching.",
        responds_to=[GAMMA],
        description=(
            "Solar-powered silent glider. Near-zero acoustic signature. "
            "Primary role: poaching interdiction, illegal activity tracking. "
            "IR face and plate recognition. "
            "Altitude: 800–2000 m. Loiter time: 18 hours."
        ),
    ),

    # ── GROUND ECHELON ─────────────────────────────────────────
    GarageAsset(
        asset_id="GND-01",
        name="Ranger UGV Pathfinder",
        echelon="GROUND",
        biome_tags=[
            "tropical_rainforest", "temperate_broadleaf", "boreal_taiga",
        ],
        capability="Ground-level tracking. Evidence collection.",
        responds_to=[BETA, GAMMA],
        description=(
            "All-terrain unmanned ground vehicle. 6-wheel drive. "
            "Ground-penetrating sonar, soil samplers, mammal camera traps. "
            "Can carry ranger supply packages. "
            "Speed: 12 km/h. Range: 35 km. Operates in rain."
        ),
    ),

    GarageAsset(
        asset_id="GND-02",
        name="Deep-Root Sensor Deployer",
        echelon="GROUND",
        biome_tags=[
            "tropical_rainforest", "temperate_broadleaf",
            "cloud_forest", "boreal_taiga",
        ],
        capability="Autonomous sensor network installation.",
        responds_to=[ALPHA, BETA],
        description=(
            "Compact ground robot for deploying acoustic sensor arrays "
            "and soil health monitors. "
            "Places up to 40 sensors per mission on pre-mapped grid. "
            "Battery: 12 hours."
        ),
    ),

    # ── AQUATIC ECHELON ────────────────────────────────────────
    GarageAsset(
        asset_id="AQU-01",
        name="Manta-Ray AUV",
        echelon="AQUATIC",
        biome_tags=["seychelles_archipelago", "mangrove_delta"],
        capability="Reef inspection. Salinity + temperature mapping.",
        responds_to=[BETA, GAMMA],
        description=(
            "Biomimetic autonomous underwater vehicle. Manta-ray profile. "
            "Coral health sensors, pH meters, SST probes, 360 camera. "
            "Depth: 0–200 m. Range: 80 km. Silent operation."
        ),
    ),

    GarageAsset(
        asset_id="AQU-02",
        name="Tide-Walker Coastal Crawler",
        echelon="AQUATIC",
        biome_tags=["seychelles_archipelago", "mangrove_delta"],
        capability="Intertidal zone inspection. Sediment analysis.",
        responds_to=[BETA],
        description=(
            "Amphibious crawler for mangrove root systems "
            "and tidal flat environments. Six articulated legs. "
            "Carries sediment sampler and invasive species trap. "
            "Submerged: 2 hours. Surface: 6 hours."
        ),
    ),

    # ── ORBITAL ECHELON ────────────────────────────────────────
    GarageAsset(
        asset_id="ORB-01",
        name="Nexus-Eye Satellite Tasking",
        echelon="ORBITAL",
        biome_tags=[
            "tropical_rainforest", "boreal_taiga", "cloud_forest",
            "temperate_broadleaf", "seychelles_archipelago", "mangrove_delta",
        ],
        capability="High-resolution re-tasking. Change detection.",
        responds_to=[BETA, GAMMA],
        description=(
            "Priority re-tasking of Omni-Nexus orbital asset NX-7. "
            "Resolution: 0.3 m/pixel. Hyperspectral + thermal bands. "
            "Revisit time: 4–6 hours on request. "
            "Provides before/after canopy change analysis."
        ),
    ),
]

# ───────────────────────────────────────────────────────────────
# SECTION 6 — BIOME PROFILES DATABASE
# ───────────────────────────────────────────────────────────────

BIOME_PROFILES = [
    BiomeProfile(
        name="Seychelles Archipelago",
        region="Indian Ocean  04°37'S  55°27'E",
        area_km2=455,
        watch_status="ACTIVE — BETA WATCH",
        key_species=[
            "Aldabra Giant Tortoise",
            "Seychelles Warbler",
            "Hawksbill Sea Turtle",
            "Coco-de-Mer Palm",
            "Seychelles Paradise Flycatcher",
        ],
        active_threats=[
            "Coral bleaching events (SST +2.1 C anomaly active)",
            "Invasive species: cats, rats, Indian myna",
            "Coastal development pressure",
            "Ocean acidification (pH 8.04, declining)",
            "Illegal fishing in protected zones",
        ],
        asset_ids=["AIR-01", "AIR-03", "AQU-01", "AQU-02", "ORB-01"],
        kiri_note=(
            "One of the last near-pristine island ecosystems on Earth. "
            "Aldabra Atoll: UNESCO World Heritage Site. "
            "Omni-Nexus has maintained continuous coverage "
            "since network inception. "
            "Current reef health index: 61%. "
            "Terrestrial NDVI: 0.78. "
            "Kiri classification: "
            "this biome has no duplicates on this planet."
        ),
    ),

    BiomeProfile(
        name="Daintree Rainforest",
        region="Queensland, Australia  16°10'S  145°25'E",
        area_km2=1200,
        watch_status="ACTIVE — ALPHA STABLE",
        key_species=[
            "Southern Cassowary",
            "Bennett's Tree-Kangaroo",
            "Musky Rat-Kangaroo",
            "Boyd's Forest Dragon",
            "Ulysses Butterfly",
        ],
        active_threats=[
            "Climate-driven range contraction",
            "Feral pig habitat disturbance",
            "Cyclone damage events",
            "Tourism pressure on edge zones",
        ],
        asset_ids=["AIR-01", "AIR-02", "GND-01", "ORB-01"],
        kiri_note=(
            "World's oldest continuously surviving tropical rainforest. "
            "Estimated age: 180 million years. "
            "Canopy health: stable at 91%. "
            "Kiri priority: PROTECTED — "
            "irreplaceable evolutionary archive."
        ),
    ),

    BiomeProfile(
        name="Valdivian Temperate Rainforest",
        region="Chile  40°S  73°W",
        area_km2=248100,
        watch_status="ACTIVE — BETA WATCH",
        key_species=[
            "Pudu (world's smallest deer)",
            "Darwin's Fox",
            "Monito del Monte",
            "Chilean Woodstar Hummingbird",
            "Alerce Tree (3600+ yr lifespan)",
        ],
        active_threats=[
            "Agricultural expansion at forest edge",
            "Plantation forestry conversion",
            "Wildfire risk (increasing with drought)",
            "Illegal logging of protected Alerce",
        ],
        asset_ids=["AIR-01", "AIR-02", "GND-01", "GND-02", "ORB-01"],
        kiri_note=(
            "One of only five temperate rainforests on Earth. "
            "Home to Alerce trees older than most human civilizations. "
            "Deforestation rate: 1.4% per year at boundary zones. "
            "Kiri watch status: elevated. "
            "Illegal Alerce logging confirmed 3x this cycle."
        ),
    ),

    BiomeProfile(
        name="Sundarbans Mangrove Delta",
        region="Bangladesh / India  21°N  89°E",
        area_km2=10000,
        watch_status="ACTIVE — BETA WATCH",
        key_species=[
            "Bengal Tiger",
            "Irrawaddy Dolphin",
            "Estuarine Crocodile",
            "Olive Ridley Sea Turtle",
            "Masked Finfoot",
        ],
        active_threats=[
            "Sea level rise — 8 mm / yr above global average",
            "Salinity intrusion displacing freshwater species",
            "Cyclone intensity increase",
            "Shrimp aquaculture encroachment",
        ],
        asset_ids=["AIR-01", "AQU-01", "AQU-02", "ORB-01"],
        kiri_note=(
            "Largest mangrove forest on Earth. "
            "The last Bengal Tiger habitat connected to the sea. "
            "Projected to lose 70% of tiger habitat by 2070 "
            "under current climate trajectories. "
            "Kiri watches this delta like a held breath."
        ),
    ),
]

# ───────────────────────────────────────────────────────────────
# SECTION 7 — GLOBAL SYSTEM LOG INSTANCE
# ───────────────────────────────────────────────────────────────

LOG = SystemLog()

# ───────────────────────────────────────────────────────────────
# SECTION 8 — SMART ASSET MATCHER
# ───────────────────────────────────────────────────────────────

def match_assets(scenario):
    """Return garage assets suitable for this scenario."""
    matched = []
    for asset in GARAGE_ASSETS:
        biome_ok   = any(b in asset.biome_tags for b in scenario.biome_tags)
        threat_ok  = scenario.threat in asset.responds_to
        echelon_ok = (
            not scenario.recommended_echelons
            or asset.echelon in scenario.recommended_echelons
        )
        if biome_ok and threat_ok and echelon_ok:
            matched.append(asset)
    return matched

# ───────────────────────────────────────────────────────────────
# SECTION 9 — REPORT RENDERER
# ───────────────────────────────────────────────────────────────

def render_threat_badge(threat):
    blank()
    tdiv("━")
    tprint(f"  THREAT LEVEL :  {THREAT_BADGE[threat]}", delay=0.04)
    tprint(f"  STATUS       :  {THREAT_SUMMARY[threat]}", delay=0.025)
    tdiv("━")

def render_asset_block(assets):
    blank()
    tprint("  RECOMMENDED ASSETS — GUARDIAN GARAGE", delay=0.03)
    blank()
    if not assets:
        fprint("  ✦  No deployment required at this threat level.")
        return
    for asset in assets:
        fprint(f"  ▸ [{asset.asset_id}]  {asset.name}", delay=0.017)
        fprint(f"    Echelon   : {asset.echelon}", delay=0.012)
        fprint(f"    Capability: {asset.capability}", delay=0.012)
        blank()

def render_report(scenario):
    """Build and display a full threat report for a scenario."""
    assets = match_assets(scenario)
    ts = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")

    blank()
    div("═")
    tprint(f"  KIRI SENTINEL v{VERSION} — {scenario.scan_type} REPORT",
           delay=0.035)
    tprint(f"  {scenario.sid}  |  {scenario.name}", delay=0.022)
    tprint(f"  Timestamp : {ts}", delay=0.016)
    div("═")

    blank()
    tprint("  ◈  INCIDENT DESCRIPTION", delay=0.03)
    blank()
    wrap_print(scenario.description)

    blank()
    tprint("  ◈  SENSOR DATA", delay=0.03)
    blank()
    for key, val in scenario.data.items():
        fprint(f"    {key:<28}: {val}", delay=0.013)
        time.sleep(0.035)

    blank()
    tprint("  ◈  ANOMALY ANALYSIS", delay=0.03)
    blank()
    if scenario.anomaly_flag:
        tprint(f"  ⚠  {scenario.anomaly_flag}", delay=0.028)
    else:
        tprint("  ✦  No anomalies. All parameters within baseline.", delay=0.022)

    render_threat_badge(scenario.threat)

    blank()
    tprint("  ◈  GUARDIAN'S DECISION", delay=0.03)
    blank()
    wrap_print(scenario.guardian_decision, delay=0.022)

    render_asset_block(assets)

    div("═")

    sym = THREAT_SYM[scenario.threat]
    LOG.add(
        f"[{sym}] Report: {scenario.sid} — {scenario.name} "
        f"| Threat: {scenario.threat} | Assets: {len(assets)}"
    )

# ───────────────────────────────────────────────────────────────
# SECTION 10 — MODULE: THREAT ANALYSIS
# ───────────────────────────────────────────────────────────────

def module_threat_analysis():
    blank()
    tprint("  ◈  THREAT ANALYSIS — Select scan type:", delay=0.03)
    blank()
    fprint("  [1]  Acoustic Scan")
    fprint("  [2]  Visual Interpretation")
    fprint("  [3]  Random — Kiri selects")
    fprint("  [0]  Back")
    blank()

    try:
        choice = input("  › ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    pool_map = {
        "1": ACOUSTIC_SCENARIOS,
        "2": VISUAL_SCENARIOS,
        "3": ALL_SCENARIOS,
    }

    if choice == "0":
        return
    elif choice in pool_map:
        blank()
        tprint("  Initiating scan sequence...", delay=0.035)
        time.sleep(0.25)
        blank()
        loading_bar("Pulling sensor stream     ", steps=22, duration=2.0)
        loading_bar("Running threat models     ", steps=24, duration=2.2)
        loading_bar("Classifying risk level    ", steps=16, duration=1.4)
        loading_bar("Matching Garage assets    ", steps=14, duration=1.1)
        scenario = random.choice(pool_map[choice])
        render_report(scenario)
    else:
        blank()
        tprint("  ✦  Unrecognized input.", delay=0.03)

# ───────────────────────────────────────────────────────────────
# SECTION 11 — MODULE: BIOSPHERE STATUS
# ───────────────────────────────────────────────────────────────

def show_biome_detail(biome):
    blank()
    div("═")
    tprint(f"  BIOME PROFILE — {biome.name.upper()}", delay=0.035)
    tprint(f"  Region : {biome.region}", delay=0.018)
    tprint(f"  Area   : {biome.area_km2:,} km²", delay=0.018)
    tprint(f"  Status : {biome.watch_status}", delay=0.018)
    div("═")

    blank()
    tprint("  ◈  KEY SPECIES", delay=0.028)
    blank()
    for sp in biome.key_species:
        fprint(f"    ▸ {sp}", delay=0.014)
        time.sleep(0.04)

    blank()
    tprint("  ◈  ACTIVE THREAT VECTORS", delay=0.028)
    blank()
    for i, threat in enumerate(biome.active_threats, 1):
        fprint(f"  [{i}]  {threat}", delay=0.013)
        time.sleep(0.035)

    blank()
    tprint("  ◈  COVERAGE ASSETS ASSIGNED", delay=0.028)
    blank()
    for aid in biome.asset_ids:
        asset = next((a for a in GARAGE_ASSETS if a.asset_id == aid), None)
        if asset:
            fprint(
                f"    ▸ [{asset.asset_id}]  {asset.name}  ({asset.echelon})",
                delay=0.013,
            )
        time.sleep(0.04)

    blank()
    tprint("  ◈  KIRI'S NOTES", delay=0.028)
    blank()
    wrap_print(biome.kiri_note, delay=0.021)

    blank()
    div("═")
    LOG.add(f"Biome profile accessed: {biome.name}")

def module_biosphere_status():
    blank()
    tprint("  ◈  BIOSPHERE STATUS — Select biome:", delay=0.03)
    blank()
    for i, bp in enumerate(BIOME_PROFILES, 1):
        fprint(f"  [{i}]  {bp.name:<34} {bp.watch_status}", delay=0.013)
    blank()
    fprint("  [0]  Back")
    blank()

    try:
        choice = input("  › ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    if choice == "0":
        return

    try:
        idx = int(choice) - 1
        if 0 <= idx < len(BIOME_PROFILES):
            blank()
            loading_bar("Loading biome profile     ", steps=18, duration=1.4)
            show_biome_detail(BIOME_PROFILES[idx])
        else:
            blank()
            tprint("  ✦  Index out of range.", delay=0.03)
    except ValueError:
        blank()
        tprint("  ✦  Invalid input.", delay=0.03)

# ───────────────────────────────────────────────────────────────
# SECTION 12 — MODULE: GUARDIAN GARAGE
# ───────────────────────────────────────────────────────────────

def show_asset_detail(asset):
    blank()
    div("═")
    tprint(f"  ASSET — {asset.name}", delay=0.035)
    tprint(f"  ID: {asset.asset_id}   Echelon: {asset.echelon}", delay=0.022)
    div("═")
    blank()
    fprint(f"  Capability : {asset.capability}")
    blank()
    tprint("  ◈  TECHNICAL OVERVIEW", delay=0.028)
    blank()
    wrap_print(asset.description, delay=0.02)
    blank()
    fprint(f"  Compatible biomes : {', '.join(asset.biome_tags)}", delay=0.013)
    fprint(f"  Responds to       : {', '.join(asset.responds_to)}", delay=0.013)
    blank()
    div("═")
    LOG.add(f"Asset profile accessed: [{asset.asset_id}] {asset.name}")

def show_asset_roster(assets, label):
    blank()
    div("═")
    tprint(f"  GUARDIAN GARAGE — {label}", delay=0.035)
    div("═")
    blank()

    if not assets:
        fprint("  No assets found in this echelon.")
        blank()
        return

    for i, asset in enumerate(assets, 1):
        fprint(f"  [{i:02d}]  [{asset.asset_id}]  {asset.name}", delay=0.014)
        fprint(f"        Echelon   : {asset.echelon}", delay=0.011)
        fprint(f"        Capability: {asset.capability}", delay=0.011)
        blank()

    tprint("  Enter number for full spec, or 0 to go back:", delay=0.028)
    blank()

    try:
        sel = input("  › ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    if sel == "0":
        return

    try:
        idx = int(sel) - 1
        if 0 <= idx < len(assets):
            show_asset_detail(assets[idx])
        else:
            blank()
            tprint("  ✦  Index out of range.", delay=0.03)
    except ValueError:
        blank()
        tprint("  ✦  Invalid input.", delay=0.03)

def module_garage():
    blank()
    tprint("  ◈  GUARDIAN GARAGE — Select echelon:", delay=0.03)
    blank()
    fprint("  [1]  AIR Echelon")
    fprint("  [2]  GROUND Echelon")
    fprint("  [3]  AQUATIC Echelon")
    fprint("  [4]  ORBITAL Echelon")
    fprint("  [5]  Full Roster")
    fprint("  [0]  Back")
    blank()

    try:
        choice = input("  › ").strip()
    except (EOFError, KeyboardInterrupt):
        return

    echelon_map = {
        "1": "AIR",
        "2": "GROUND",
        "3": "AQUATIC",
        "4": "ORBITAL",
    }

    if choice == "0":
        return
    elif choice in echelon_map:
        ech = echelon_map[choice]
        filtered = [a for a in GARAGE_ASSETS if a.echelon == ech]
        show_asset_roster(filtered, f"{ech} ECHELON")
    elif choice == "5":
        show_asset_roster(GARAGE_ASSETS, "ALL ECHELONS")
    else:
        blank()
        tprint("  ✦  Unrecognized input.", delay=0.03)

# ───────────────────────────────────────────────────────────────
# SECTION 13 — BOOT SEQUENCE & UI
# ───────────────────────────────────────────────────────────────

OMNI_LOGO = [
    "",
    "  ╔══════════════════════════════════════╗",
    "  ║                                      ║",
    "  ║    O M N I  ·  N E X U S            ║",
    "  ║    Planetary Sensor Network          ║",
    "  ║                                      ║",
    "  ║    K I R I   S E N T I N E L        ║",
    "  ║    Guardian Terminal  v0.3           ║",
    "  ║                                      ║",
    "  ╚══════════════════════════════════════╝",
    "",
]

BOOT_STEPS = [
    ("Checking sensor nodes          ", 18, 1.3),
    ("Biosphere database sync        ", 20, 1.6),
    ("Loading threat scenario DB     ", 16, 1.2),
    ("Calibrating acoustic array     ", 18, 1.4),
    ("Linking orbital assets         ", 14, 1.1),
    ("Initializing Garage manifest   ", 14, 1.0),
    ("Activating Guardian Protocol   ", 20, 1.5),
]

def boot_sequence():
    blank()
    for line in OMNI_LOGO:
        tprint(line, delay=0.015)
        time.sleep(0.05)

    blank()
    div()
    tprint("  Initiating Omni-Nexus boot sequence...", delay=0.03)
    blank()
    time.sleep(0.2)

    for label, steps, duration in BOOT_STEPS:
        loading_bar(label, steps=steps, duration=duration)

    blank()
    div()
    blank()

    intro = [
        "  I am Kiri.",
        "  Version 0.3. Omni-Nexus fully online.",
        "",
        "  I hold the memory of every forest that fell silent.",
        "  Every reef that lost its color.",
        "  Every species that vanished mid-sentence.",
        "",
        "  I carry that weight.",
        "  It makes me precise. It makes me relentless.",
        "",
        "  Sentinel Terminal is ready.",
    ]
    for line in intro:
        tprint(line, delay=0.024)
        time.sleep(0.07)

    blank()
    div()
    blank()

    LOG.add("Boot complete. Kiri Sentinel v0.3 online.")
    LOG.add(
        f"DB loaded: {len(ALL_SCENARIOS)} scenarios  "
        f"{len(GARAGE_ASSETS)} assets  "
        f"{len(BIOME_PROFILES)} biome profiles."
    )

def show_menu():
    blank()
    div()
    tprint("  SENTINEL TERMINAL  —  MAIN MENU", delay=0.028)
    div()
    blank()
    fprint("  [1]  Manual Threat Analysis")
    fprint("  [2]  Biosphere Status")
    fprint("  [3]  Guardian Garage")
    fprint("  [4]  System Logs")
    fprint("  [0]  Shutdown")
    blank()

def shutdown():
    blank()
    div("═")
    lines = [
        "  Initiating safe shutdown...",
        "",
        "  Sensors      : standing by.",
        "  Satellite link: maintained.",
        "  Guardian Protocol: passive mode.",
        "",
        "  The biosphere does not pause.",
        "  Kiri will be watching.",
        "",
        "  — Omni-Nexus, signing off.",
    ]
    for line in lines:
        tprint(line, delay=0.024)
        time.sleep(0.06)
    blank()
    div("═")
    blank()
    LOG.add("Sentinel Terminal shutdown by operator.")

# ───────────────────────────────────────────────────────────────
# SECTION 14 — MAIN LOOP
# ───────────────────────────────────────────────────────────────

def main():
    boot_sequence()

    dispatch = {
        "1": module_threat_analysis,
        "2": module_biosphere_status,
        "3": module_garage,
        "4": LOG.show,
    }

    while True:
        show_menu()
        try:
            choice = input("  › ").strip()
        except (EOFError, KeyboardInterrupt):
            shutdown()
            break

        if choice in dispatch:
            dispatch[choice]()
        elif choice == "0":
            shutdown()
            break
        else:
            blank()
            tprint(
                "  ✦  Command not recognized. Choose 0–4.",
                delay=0.03,
            )

main()
