"""Verify the reel kit BOM and filament roles before publishing."""
import unittest
from collections import Counter
from working_gridfinity import CAP, GEAR, DEPTHS, core, plate
from working_project_summary import build_plates

class ReelPrintProjectTests(unittest.TestCase):
    def test_complete_reel_kits_have_four_pieces_and_expected_colours(self):
        plates=build_plates()
        self.assertEqual(len(plates), 12)
        self.assertEqual(Counter(row.part_id for row in plates), {CAP:4, plate(2):4, plate(3):4})
        for row in plates:
            self.assertEqual(len(row.pieces),4)
            self.assertEqual(row.slots(), [1,1,4,4])
            self.assertEqual(len(row.source_stls),3)
