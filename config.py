from pathlib import Path

ROOT = Path(__file__).parent
MODEL_PATH = ROOT / "runs" / "detect" / "runs" / "baseline_ds4" / "weights" / "best.pt"

# class_name: (estimated weight in grams, scrap rate Rs/kg)
ESTIMATES = {
    "Can": (15, 80),
    "HDPE": (40, 30),
    "PET_Bottle": (20, 12),
    "Plastic_wrapper": (5, 3),
    "Tetrapak": (25, 5),
}
DEFAULT = (20, 10)

# Jinke email se Admin page dikhega
ADMIN_EMAILS = ["pranavcpatil16@gmail.com"]