# Non-deterministic Turing Machine Simulator

This project implements a non-deterministic Turing Machine (NDTM) in
Python.\
Transition rules are defined in a text file, and the simulator runs on a
given initial tape until a halting state (`halt`) is reached. The
execution trace of each step is printed.

## Project Structure

    .
    ├── Turing.py          # Core Turing Machine implementation
    ├── main.py            # Entry point – reads tape and instruction file
    ├── TuringTest.py           # Unit tests (unittest framework)
    └── README.md          # Project documentation

## Requirements

-   Python 3.8 or higher

## Usage

### Running the Turing Machine

From the project root, run:

``` bash
python main.py <tape> <instruction_file>
```

**Arguments:**
1. `tape` -- a string representing the initial tape
content (e.g., `000`).\
2. `instruction_file` -- a `.txt` file containing transition rules.

### Transition File Format

Each line defines a transition rule in the format:

    <current_state> <current_symbol> <new_symbol> <direction> <new_state>

-   `current_state` -- current state of the machine (e.g., `init`,
    `q1`)
-   `current_symbol` -- symbol currently under the head
-   `new_symbol` -- symbol to write on the tape
-   `direction` -- head movement (`L` = left, `R` = right)
-   `new_state` -- next state after transition

Any state name starting with `halt` is treated as a halting state.

**Example (`example_rules.txt`):**

    init 0 1 R halt

This rule replaces the first `0` with `1`, moves the head one cell to
the right, and halts.

### Example Run

``` bash
python main.py 0 example_rules.txt
```

**Output:**

    0 init
    ^

    1 halt
    ^

## Testing

The project includes a suite of unit tests using Python's unittest
framework.\
Run the tests with:

``` bash
python -m unittest TuringTest.py
```