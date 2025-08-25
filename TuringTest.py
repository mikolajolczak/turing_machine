import unittest
from io import StringIO
import sys

from Turing import Turing

class TestTuringMachine(unittest.TestCase):

    def setUp(self):
        # Redirect standard output so we can capture printed results of the Turing machine
        self.held_stdout = sys.stdout
        sys.stdout = StringIO()

    def tearDown(self):
        # Restore original standard output after each test
        sys.stdout = self.held_stdout

    def get_output(self):
        # Helper function to return the captured output
        return sys.stdout.getvalue()

    def test_halt_immediately(self):
        # Test: machine halts immediately after one transition
        transitions = {
            ("init", "0"): [("0", "R", "halt")]
        }
        tm = Turing("0", transitions)
        tm.run()
        output = self.get_output()
        self.assertIn("halt", output)  # Verify that halt state is reached

    def test_simple_increment(self):
        # Test: machine replaces '0' with '1' and halts
        transitions = {
            ("init", "0"): [("1", "R", "halt")]
        }
        tm = Turing("0", transitions)
        tm.run()
        output = self.get_output()
        # Verify printed trace of transition from init state to halt state
        self.assertIn("0init\n^\n1_halt\n^\n", output.replace(" ", ""))

    def test_no_transition(self):
        # Test: if no transition is defined, step() should return False and produce no output
        transitions = {}
        tm = Turing("0", transitions)
        result = tm.step("init", 0, list("0"), [])
        self.assertFalse(result)  # No valid transition
        output = self.get_output()
        self.assertEqual(output, "")  # Nothing should be printed

    def test_move_left_right(self):
        # Test: machine moves right, then left, then halts
        transitions = {
            ("init", "0"): [("0", "R", "middle")],
            ("middle", "0"): [("0", "L", "halt")]
        }
        tm = Turing("00", transitions)
        tm.run()
        output = self.get_output()
        self.assertIn("halt", output)  # Should reach halt state

    def test_non_deterministic_choice(self):
        # Test: machine has two possible transitions (non-deterministic)
        # Either goes to state 'a' then halts, or halts directly
        transitions = {
            ("init", "0"): [("0", "R", "a"), ("0", "R", "halt")],
            ("a", "0"): [("0", "R", "halt")]
        }
        tm = Turing("0", transitions)
        tm.run()
        output = self.get_output()
        self.assertIn("halt", output)  # Halt should always be reachable

if __name__ == "__main__":
    unittest.main()
