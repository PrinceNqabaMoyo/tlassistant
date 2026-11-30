import xml.etree.ElementTree as ET
import json
import os
import subprocess
from pathlib import Path
from PIL import Image, ImageOps
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RAW_SVG_PATH = ROOT / "public" / "diagrams" / "source_plates" / "human_skeleton_raw.svg"
CLEAN_SVG_PATH = ROOT / "public" / "diagrams" / "human_skeleton_unlabeled.svg"
TEXTBOOK_JPG = ROOT / "public" / "diagrams" / "human_skeleton_textbook.jpg"
STIPPLE_JPG = ROOT / "public" / "diagrams" / "human_skeleton_exam_stipple.jpg"
ANCHORS_JSON = ROOT / "caps-ai-backend" / "app" / "data" / "diagram_anchors" / "human_skeleton.json"

def clean_svg_and_extract_anchors():
    tree = ET.parse(RAW_SVG_PATH)
    root = tree.getroot()

    layer1 = None
    for g in root.findall("{http://www.w3.org/2000/svg}g"):
        if g.attrib.get("id") == "layer1":
            layer1 = g
            break

    # Raw coordinates map from SVG lines
    # Original SVG viewBox is 0 0 435.687 841.89
    # In standard 600x480 viewBox:
    # Target height = 450, scale = 450 / 841.89 = 0.5345
    # Scaled width = 435.687 * 0.5345 = 232.87
    # Centered x offset = (600 - 232.87) / 2 = 183.56
    # y offset = 15.0

    SCALE = 450.0 / 841.89001
    OFFSET_X = (600.0 - (435.68701 * SCALE)) / 2.0  # ~183.56
    OFFSET_Y = 15.0

    def to_600(rx, ry):
        return [round(OFFSET_X + rx * SCALE, 1), round(OFFSET_Y + ry * SCALE, 1)]

    # Canonical human skeleton anchors with biological descriptions and default boxes for Callouts
    raw_anchors = {
        "cranium": {
            "name": "Cranium",
            "synonyms": ["cranium", "skull cap", "braincase", "cranial bones"],
            "raw": [205.7, 54.0],
            "side": "left",
            "default_box": [60, 45],
            "description": "Eight flat cranial bones fused by immovable sutures, enclosing and protecting the brain."
        },
        "facial_bones": {
            "name": "Facial Bones",
            "synonyms": ["facial bones", "viscerocranium", "face bones"],
            "raw": [205.7, 85.0],
            "side": "left",
            "default_box": [60, 75],
            "description": "Fourteen irregular bones forming the anterior framework of the face, eye orbits, and nasal cavities."
        },
        "mandible": {
            "name": "Mandible",
            "synonyms": ["mandible", "lower jaw", "jaw bone"],
            "raw": [206.8, 118.8],
            "side": "left",
            "default_box": [60, 105],
            "description": "Strongest and only movable bone of the skull, articulating at the temporomandibular joint for mastication and speech."
        },
        "cervical_vertebrae": {
            "name": "Cervical Vertebrae (C1-C7)",
            "synonyms": ["cervical vertebrae", "neck vertebrae", "cervical spine", "atlas", "axis"],
            "raw": [200.5, 100.0],
            "side": "left",
            "default_box": [60, 135],
            "description": "Seven neck vertebrae supporting the head and facilitating head rotation (atlas and axis)."
        },
        "clavicle": {
            "name": "Clavicle (Collarbone)",
            "synonyms": ["clavicle", "collarbone", "clavicula"],
            "raw": [245.0, 151.7],
            "side": "right",
            "default_box": [540, 85],
            "description": "S-shaped strut bone of the pectoral girdle transmitting upper limb forces to the axial skeleton."
        },
        "scapula": {
            "name": "Scapula (Shoulder Blade)",
            "synonyms": ["scapula", "shoulder blade"],
            "raw": [266.2, 181.0],
            "side": "right",
            "default_box": [540, 115],
            "description": "Flat triangular bone of the pectoral girdle providing socket (glenoid cavity) for the humerus."
        },
        "sternum": {
            "name": "Sternum (Breastbone)",
            "synonyms": ["sternum", "breastbone", "manubrium", "xiphoid"],
            "raw": [205.0, 195.4],
            "side": "left",
            "default_box": [60, 165],
            "description": "Flat central anterior bone of the chest cage anchoring true costal cartilages and protecting the heart."
        },
        "ribs": {
            "name": "Rib Cage (Costae)",
            "synonyms": ["ribs", "rib cage", "costae", "costal cage"],
            "raw": [235.0, 218.0],
            "side": "right",
            "default_box": [540, 145],
            "description": "Twelve pairs of curved bones (true, false, floating) protecting thoracic organs and mediating pulmonary ventilation."
        },
        "thoracic_vertebrae": {
            "name": "Thoracic Vertebrae (T1-T12)",
            "synonyms": ["thoracic vertebrae", "dorsal vertebrae", "thoracic spine"],
            "raw": [200.5, 175.0],
            "side": "left",
            "default_box": [60, 195],
            "description": "Twelve thoracic vertebrae articulating with the ribs to form the rigid posterior thoracic cage."
        },
        "humerus": {
            "name": "Humerus",
            "synonyms": ["humerus", "upper arm bone"],
            "raw": [314.8, 288.0],
            "side": "right",
            "default_box": [540, 175],
            "description": "Long bone of the brachium articulating proximally at the shoulder glenoid cavity and distally at the elbow."
        },
        "lumbar_vertebrae": {
            "name": "Lumbar Vertebrae (L1-L5)",
            "synonyms": ["lumbar vertebrae", "lumbar spine", "lower back vertebrae"],
            "raw": [198.7, 294.4],
            "side": "left",
            "default_box": [60, 225],
            "description": "Five robust vertebrae with heavy vertebral bodies adapted to bear upper body mass."
        },
        "radius": {
            "name": "Radius",
            "synonyms": ["radius", "lateral forearm bone"],
            "raw": [337.2, 343.3],
            "side": "right",
            "default_box": [540, 205],
            "description": "Lateral forearm bone rotating around the ulna to allow pronation and supination of the hand."
        },
        "ulna": {
            "name": "Ulna",
            "synonyms": ["ulna", "medial forearm bone"],
            "raw": [318.0, 330.4],
            "side": "right",
            "default_box": [540, 235],
            "description": "Medial forearm bone featuring the olecranon process that forms the hinge joint of the elbow."
        },
        "pelvic_girdle": {
            "name": "Pelvic Girdle (Pelvis)",
            "synonyms": ["pelvic girdle", "pelvis", "hip bone", "innominate bone", "ilium", "ischium", "pubis"],
            "raw": [243.9, 359.1],
            "side": "left",
            "default_box": [60, 255],
            "description": "Fused ilium, ischium, and pubis providing acetabular socket for femur and supporting abdominal viscera."
        },
        "sacrum": {
            "name": "Sacrum",
            "synonyms": ["sacrum", "sacral vertebrae"],
            "raw": [197.0, 372.3],
            "side": "left",
            "default_box": [60, 285],
            "description": "Five fused triangular vertebrae anchoring the pelvic girdle at the sacroiliac joint."
        },
        "coccyx": {
            "name": "Coccyx (Tailbone)",
            "synonyms": ["coccyx", "tailbone"],
            "raw": [197.0, 386.6],
            "side": "left",
            "default_box": [60, 315],
            "description": "Four fused vestigial caudal vertebrae providing pelvic floor muscular attachment."
        },
        "carpals": {
            "name": "Carpals (Wrist Bones)",
            "synonyms": ["carpals", "wrist bones", "carpus"],
            "raw": [346.0, 415.2],
            "side": "right",
            "default_box": [540, 265],
            "description": "Eight small gliding carpal bones arranged in two rows providing multi-axial wrist flexibility."
        },
        "metacarpals": {
            "name": "Metacarpals (Palm Bones)",
            "synonyms": ["metacarpals", "palm bones", "metacarpus"],
            "raw": [359.1, 436.9],
            "side": "right",
            "default_box": [540, 295],
            "description": "Five miniature long bones radiating across the palm of the hand."
        },
        "phalanges_hand": {
            "name": "Phalanges (Finger Bones)",
            "synonyms": ["phalanges of hand", "finger bones", "digits"],
            "raw": [365.6, 455.2],
            "side": "right",
            "default_box": [540, 325],
            "description": "Fourteen digital bones (two in pollex, three in each finger) enabling dexterous manipulation."
        },
        "femur": {
            "name": "Femur (Thighbone)",
            "synonyms": ["femur", "thighbone", "thigh bone"],
            "raw": [233.1, 561.7],
            "side": "left",
            "default_box": [60, 345],
            "description": "Longest, heaviest, and strongest bone in the human body bearing the full weight of bipedal locomotion."
        },
        "patella": {
            "name": "Patella (Kneecap)",
            "synonyms": ["patella", "kneecap", "knee cap"],
            "raw": [235.3, 595.0],
            "side": "left",
            "default_box": [60, 375],
            "description": "Sesamoid bone embedded within the quadriceps tendon protecting the knee joint and increasing quadriceps leverage."
        },
        "tibia": {
            "name": "Tibia (Shinbone)",
            "synonyms": ["tibia", "shinbone", "shin bone", "medial leg bone"],
            "raw": [228.2, 625.6],
            "side": "left",
            "default_box": [60, 405],
            "description": "Large weight-bearing medial bone of the lower leg articulating with femur, fibula, and talus."
        },
        "fibula": {
            "name": "Fibula (Calf Bone)",
            "synonyms": ["fibula", "calf bone", "lateral leg bone"],
            "raw": [241.3, 661.6],
            "side": "left",
            "default_box": [60, 435],
            "description": "Slender lateral non-weight-bearing leg bone providing muscle attachment and lateral ankle stabilization."
        },
        "tarsals": {
            "name": "Tarsals (Ankle Bones)",
            "synonyms": ["tarsals", "ankle bones", "tarsus", "talus", "calcaneus"],
            "raw": [232.7, 767.5],
            "side": "right",
            "default_box": [540, 355],
            "description": "Seven tarsal bones including talus and calcaneus (heel) absorbing impact and forming longitudinal foot arches."
        },
        "metatarsals": {
            "name": "Metatarsals (Foot Bones)",
            "synonyms": ["metatarsals", "instep bones", "metatarsus"],
            "raw": [232.7, 788.0],
            "side": "right",
            "default_box": [540, 385],
            "description": "Five long bones of the foot instep supporting body weight during propulsion."
        },
        "phalanges_foot": {
            "name": "Phalanges (Toe Bones)",
            "synonyms": ["phalanges of foot", "toe bones", "toes"],
            "raw": [238.5, 811.5],
            "side": "right",
            "default_box": [540, 415],
            "description": "Fourteen digital bones of the toes providing terminal balance and push-off lever during walking."
        }
    }

    anchors_dict = {}
    for key, data in raw_anchors.items():
        rx, ry = data["raw"]
        pt = to_600(rx, ry)
        anchors_dict[key] = {
            "name": data["name"],
            "synonyms": data["synonyms"],
            "anchor": pt,
            "default_box": data["default_box"],
            "side": data["side"],
            "grades": ["g10"],
            "description": data["description"]
        }

    manifest = {
        "master": "human_skeleton",
        "view": "anterior_anatomical_position",
        "viewBox": "0 0 600 480",
        "anchors": anchors_dict
    }

    ANCHORS_JSON.parent.mkdir(parents=True, exist_ok=True)
    ANCHORS_JSON.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {len(anchors_dict)} anchors to {ANCHORS_JSON}")

    # Remove layer1 from SVG
    if layer1 is not None:
        root.remove(layer1)

    # Save cleaned SVG
    tree.write(str(CLEAN_SVG_PATH), encoding="utf-8", xml_declaration=True)
    print(f"Saved unlabeled SVG to {CLEAN_SVG_PATH}")

if __name__ == "__main__":
    clean_svg_and_extract_anchors()
