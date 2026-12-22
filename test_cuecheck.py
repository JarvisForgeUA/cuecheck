import unittest
from cuecheck import check

A = "1\n00:00:00,000 --> 00:00:02,000\nПривет"
B = "2\n00:00:02,000 --> 00:00:03,000\nHello"


class Checks(unittest.TestCase):
    def test_cases(self):
        for text, expected in [
            ("\ufeff" + (A+"\n\n"+B).replace("\n","\r\n"), []),
            (" ", ["empty_file"]),
            (A[2:], ["missing_index"]),
            (B, ["index_sequence"]),
            (A.replace("02,", "62,"), ["invalid_time"]),
            (A.replace("02,", "00,"), ["invalid_duration"]),
            (A.split("Привет")[0], ["empty_caption"]),
            (A+"\n"+B, ["missing_separator"]),
            (A+"\n\n"+B.replace("02,", "01,"), ["overlap"]),
            (B+"\n\n"+A, ["index_sequence","index_sequence","out_of_order"]),
        ]:
            with self.subTest(text=text):
                self.assertEqual([i["code"] for i in check(text)], expected)
