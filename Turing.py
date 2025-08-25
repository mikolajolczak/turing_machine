from typing import List, Dict, Tuple


class Turing:
    """
    Represents a non-deterministic Turing Machine.
    """

    def __init__(self, tape:str, transitions:Dict) -> None:
        """
        Initializes the Turing machine.

        :param tape: A string representing the initial tape content.
        :param transitions: A dictionary mapping (state, symbol) to a list of (new_symbol, direction, new_state).
        """
        self.initial_tape = list(tape)
        self.transitions = transitions

    @staticmethod
    def print_tape_state(tape:List[str], head_position: int, state:str) -> None:
        """
        Displays the current tape, head position, and state.

        :param tape: The tape as a list of symbols.
        :param head_position: The current position of the head on the tape.
        :param state: The current state of the Turing Machine.
        """
        tape_str = ''.join(tape)
        head_marker = ' ' * head_position + '^'
        print(f"{tape_str} {state}")
        print(head_marker)

    def step(self, state:str, head_position:int, tape:List[str], steps: List[Tuple[List[str], int, str]]) -> bool:
        """
        Executes one step of the Turing Machine recursively.

        :param state: The current state of the Turing Machine.
        :param head_position: The current position of the head on the tape.
        :param tape: The current tape as a list of symbols.
        :param steps: A list of steps taken to reach the current state.
        :return: True if a halting state is reached, False otherwise.
        """
        steps.append((tape[:], head_position, state))

        if state.startswith("halt"):
            self.print_halt_path(steps)
            return True  # A halting state is reached

        current_symbol = tape[head_position]
        possible_actions = self.transitions.get((state, current_symbol), [])

        if not possible_actions:
            return False  # No possible transitions

        for action in possible_actions:
            new_symbol, direction, new_state = action
            new_tape = tape[:]
            new_head_position = head_position

            # Update the tape and head position
            new_tape[new_head_position] = new_symbol

            if direction == 'R':
                new_head_position += 1
                if new_head_position == len(new_tape):
                    new_tape.append('_')
            elif direction == 'L':
                if tape[head_position] == '_':
                    new_tape.pop(head_position)
                if new_head_position > 0:
                    new_head_position -= 1
                else:
                    new_tape.insert(0, '_')
                    new_head_position = 0

            # Recursively call step for the new state
            if self.step(new_state, new_head_position, new_tape, steps.copy()):
                return True

        return False

    def run(self) -> None:
        """
        Runs the Turing Machine from the initial state until a halting state is reached.
        """
        self.step("init", 0, self.initial_tape, [])

    @staticmethod
    def print_halt_path(steps:List[Tuple[List[str], int, str]])-> None:
        """
        Displays the sequence of steps that led to a halting state.

        :param steps: A list of steps where each step is a tuple (tape, head_position, state).
        """
        for tape, head_position, state in steps:
            tape_str = ''.join(tape)
            head_marker = ' ' * head_position + '^'
            print(f"{tape_str} {state}")
            print(head_marker)