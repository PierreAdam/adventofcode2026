from pathlib import Path

sequence = "roygbv"
seq_len = len(sequence)

def execute(program: str) -> int:
    at:int = 0

    for wp in program:
        pos = at % seq_len
        idx = sequence.find(wp, pos)
        if idx == -1:
            idx = sequence.find(wp)
            at += seq_len - pos + idx
        elif idx == pos:
            at += seq_len
        else:
            at += idx - pos

    return at

def alterProgram(program: str) -> str:
    alter_sequence = sequence[0] + sequence[:0:-1]
    return "".join(letter * program.count(letter) for letter in alter_sequence)

program = Path(__file__).with_name("input.txt").read_text().strip()
print("Part 1: " + str(execute(program)))
print("Part 2: " + str(execute(alterProgram(program))))

