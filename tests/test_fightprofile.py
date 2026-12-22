import unittest
from dataclasses import replace

from fightprofile import Seat, audit, plan, sample, simulate


class FightProfileTest(unittest.TestCase):
    def setUp(self):
        self.seats, self.profiles = sample()

    def test_distinct_objects_for_repeated_profile(self):
        planned = plan(self.seats, self.profiles)
        self.assertEqual(planned[2].profile, planned[3].profile)
        self.assertNotEqual(planned[2].instance, planned[3].instance)
        self.assertEqual(audit(planned, simulate(planned)), [])

    def test_voice_and_model_match_independent_profiles(self):
        planned = plan(self.seats, self.profiles)
        self.assertEqual([p.voice for p in planned], ["voice-1", "voice-2", "voice-3", "voice-3"])
        self.assertEqual(planned[1].model, "model-blue")

    def test_alias_detected(self):
        planned = plan(self.seats, self.profiles)
        errors = audit(planned, simulate(planned, defect=True))
        self.assertTrue(any("reutilizada" in x for x in errors))
        self.assertTrue(any("model incorrecto" in x for x in errors))
        self.assertTrue(any("voice incorrecto" in x for x in errors))

    def test_missing_and_unexpected_seat(self):
        planned = plan(self.seats, self.profiles)
        actual = planned[:-1] + [replace(planned[-1], number=5)]
        errors = audit(planned, actual)
        self.assertEqual(errors, ["P4: no fue cargada.", "P5: casilla inesperada."])

    def test_duplicate_seat_rejected(self):
        with self.assertRaises(ValueError):
            plan(self.seats[:-1] + [replace(self.seats[-1], number=3)], self.profiles)

    def test_unknown_profile_rejected(self):
        with self.assertRaises(ValueError):
            plan([Seat(1, "human", "no-such-profile"), self.seats[1]], self.profiles)

    def test_human_required(self):
        with self.assertRaises(ValueError):
            plan([Seat(1,"cpu","red"), Seat(2,"cpu","blue")], self.profiles)

    def test_duel_and_three_slots(self):
        for count in (2,3):
            expected = plan(self.seats[:count], self.profiles)
            self.assertEqual(len(expected), count)
            self.assertFalse(audit(expected, simulate(expected)))

    def test_duplicate_actual_seat_detected(self):
        expected = plan(self.seats, self.profiles)
        self.assertIn("Casillas duplicadas en la carga.", audit(expected, expected + [expected[0]]))


if __name__ == "__main__":
    unittest.main()
