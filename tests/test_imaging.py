import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.imaging.morphometry import circularity
from helix_lab.imaging.segmentation import otsu_threshold
from helix_lab.imaging.tiling import generate_tile_coords


class TestImaging(unittest.TestCase):
    def test_tiling(self):
        boxes = generate_tile_coords(512, 512, tile_size=256, overlap=32)
        self.assertGreaterEqual(len(boxes), 4)

    def test_otsu_and_morphometry(self):
        t = otsu_threshold([0.1] * 20 + [0.9] * 20)
        self.assertGreater(t, 0.1)
        self.assertLess(t, 0.9)
        self.assertAlmostEqual(circularity(3.14159265, 6.2831853), 1.0, places=4)


if __name__ == "__main__":
    unittest.main()
