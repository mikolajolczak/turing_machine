import sys
from Turing import Turing

if __name__ == "__main__":
    """
    Entry point for running the non-deterministic Turing Machine.

    Expects two command-line arguments:
    1. tape: A string representing the initial tape content.
    2. instruction_file: A file containing the state transition rules.
    """
    # Read the tape and instruction file from command-line arguments
    tape = sys.argv[1]
    instruction_file = sys.argv[2]

    # Initialize the transitions dictionary
    transitions = {}

    # Read transitions from the instruction file
    with open(instruction_file, 'r') as file:
        for line in file:
            # Parse the transition rule from each line
            instructions = line.strip().split(" ")
            if instructions:
                current_state = instructions[0]
                current_symbol = instructions[1]
                new_symbol = instructions[2]
                direction = instructions[3]
                new_state = instructions[4]

                # Store the transition in the dictionary, allowing multiple actions
                if (current_state, current_symbol) not in transitions:
                    transitions[(current_state, current_symbol)] = []
                transitions[(current_state, current_symbol)].append((new_symbol, direction, new_state))

    # Create and run the non-deterministic Turing Machine
    turing_machine = Turing(tape, transitions)
    turing_machine.run()
