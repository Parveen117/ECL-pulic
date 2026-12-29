import unittest
from ecl.history_closure import certify_history, replay, demo, normalize
from ecl.closure_engine import unit_circle_trajectory

class HistoryClosureTests(unittest.TestCase):
    def test_noncompensatory_collision(self):
        certs=demo()
        self.assertTrue(all(c["base_certificate"]["classification"]=="COMMIT" for c in certs))
        self.assertEqual([c["classification"] for c in certs],["COMMIT","REJECT","HOLD","COMMIT","REJECT"])
        self.assertNotEqual(certs[0]["certificate_hash"],certs[3]["certificate_hash"])

    def test_old_reject_and_hold_not_overridden(self):
        for samples in [unit_circle_trajectory(rupture_index=32,rupture_size=.25),
                        unit_circle_trajectory(radial_bias=.06)]:
            a=certify_history(samples,signs=[1],expected=[],observed=[],target="literal")
            self.assertNotEqual(a["classification"],"COMMIT")

    def test_replay_binding_and_validation(self):
        s=unit_circle_trajectory(5)
        c=certify_history(s,signs=[1],expected=[1],observed=[1],target="literal")
        self.assertEqual(replay(s,c,signs=[1],expected=[1],observed=[1],target="literal"),c)
        with self.assertRaises(ValueError): replay(s,c,signs=[1],expected=[],observed=[1],target="literal")
        for bad in ([True],[0],[3]):
            with self.assertRaises(ValueError): normalize(bad,2)
