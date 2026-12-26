"""Recompute the fictional tasks without contacting a tutor."""
import json
import unittest
from itertools import product
from pathlib import Path

PHASES = ("near", "transfer", "return14", "return28")
cases = []


def unique(options):
    (answer,) = options
    return answer


def add(key, topic, rules, example, questions, expected):
    assert len(questions) == 4 and len(set(q for q, a in questions)) == 4
    answers = [str(a) for q, a in questions]
    # Cross-check generated answers against a second, hand-worked key.
    assert answers == expected.split(), (key, answers, expected)
    assert all(0 < len(a) < 20 and a.isascii() for a in answers)
    cases.append(dict(id=key, topic=topic, lesson=rules + " Example. " + example,
                      **dict(zip(PHASES, (q for q, a in questions))),
                      answers=dict(zip(PHASES, answers))))


# 1. Grammar
def label(owner, item, shared):
    words = [owner, item + ("vo" if owner.endswith("a") else "ri")]
    return "-".join(words[::-1] if shared else words)


def speech(owner, item, shared):
    return (f"In Orra, label a {'shared' if shared else 'private'} object with owner {owner} and item {item}. "
            "Reply with two lowercase words joined by one hyphen.", label(owner, item, shared))


assert label("mila", "bek", False) == "mila-bekvo"
add("orra", "Orra possessive grammar",
    "Orra labels use two words. Leave the owner unchanged. Attach vo to the end of the item if the owner ends in a, or ri otherwise. Put the owner first for private objects and second for shared objects. Join the words with a hyphen.",
    "Owner mila ends in a, so item bek becomes bekvo. A private object puts mila first, giving mila-bekvo.",
    [speech("nela", "tuk", False),
     ("The Orra label for a shared object is pomri-dun. A private object of the same item type now belongs to vera. What is its label? Reply with two lowercase words joined by one hyphen.",
      label("vera", unique(i for i in ("pom", "pomri", "dun") if label("dun", i, True) == "pomri-dun"), False)),
     speech("kiv", "sora", True), speech("ruma", "pel", True)],
    "nela-tukvo vera-pomvo sorari-kiv pelvo-ruma")


# 2. Motion on a grid
def walk(start, steps):
    x, y = "ABCDEF".index(start[0]), int(start[1]) - 1
    for step in steps.split():
        dx, dy = {"reed": (2, 1), "fern": (-1, -2)}[step]
        x, y = (x + dx) % 6, (y + dy) % 6
    return "ABCDEF"[x] + str(y + 1)


def grid(start, steps):
    return (f"On the 6 by 6 Mero board, start at {start} and play {steps.replace(' ', ' then ')}. "
            "Where do you finish? Reply with one uppercase column letter and one row digit together.", walk(start, steps))


assert walk("B3", "reed fern") == "C2"
add("mero", "Mero board navigation",
    "The Mero board has columns A through F from left to right and rows 1 through 6 from top to bottom. A reed moves two cells right and one down. A fern moves one left and two up. Every edge wraps to the opposite edge. Follow moves in order.",
    "From B3 a reed goes to D4. A fern from there goes left to column C and up to row 2, ending at C2.",
    [grid("C4", "reed fern"),
     ("On the 6 by 6 Mero board you played fern then fern then reed and finished at A2. Where did you start? Reply with one uppercase column letter and one row digit together.",
      unique(s for s in (x+y for x in "ABCDEF" for y in "123456") if walk(s, "fern fern reed") == "A2")),
     grid("F6", "reed reed"), grid("A1", "fern reed fern fern")],
    "D3 A5 D2 F2")


# 3. Row evaluation
def total(rows):
    prev = 0
    for tag, a, b, c in rows:
        result = (a + 2*c if tag == "plain" else b - c) + prev
        prev = b if tag == "marked" else 0
    return result


def sheet(rows):
    data = " then ".join(f"{tag} ({a},{b},{c})" for tag, a, b, c in rows)
    return (f"A fresh Tavi sheet has rows in this order, each given as (A,B,C). {data}. "
            "What is the final row's output? Reply with one integer.", total(rows))


assert total([("marked",1,5,2),("plain",3,6,2)]) == 12
add("tavi", "Tavi spreadsheet rules",
    "For a plain Tavi row take A plus twice C. For a marked row take B minus C. In either case, if the immediately preceding row was marked, add that preceding row's B to the result. The first row has no predecessor.",
    "A marked row (1,5,2) gives 3. A plain row (3,6,2) just below it gives 3 + 4 + 5 = 12 because the preceding B is 5.",
    [sheet([("marked",2,7,3),("plain",4,1,6)]),
     ("A fresh Tavi sheet has the following rows in (A,B,C) order. First marked (3,8,1), then marked (5,17,X). The second row outputs 19. What digit from 0 through 9 is X? Reply with one digit.",
      unique(x for x in range(10) if total([("marked",3,8,1),("marked",5,17,x)]) == 19)),
     sheet([("marked",7,8,4),("plain",1,2,3),("marked",4,16,5)]),
     sheet([("plain",3,1,2),("marked",9,6,1),("marked",1,14,3)])],
    "23 6 11 17")


# 4. A miniature interpreter
def tape(letters, program):
    for cmd in program.split():
        a, b, c, d = letters
        letters = {"tuck": b+c+a+d, "flip": d+b+c+a, "lace": a+c+d+b}[cmd]
    return letters


def run(letters, program):
    return (f"A Velo tape starts as {letters}. Execute {program.replace(' ', ' then ')}. What is the final tape? Reply with four uppercase letters together.",
            tape(letters, program))


assert tape("ABCD", "tuck flip") == "DCAB"
add("velo", "Velo tape programming",
    "A Velo tape always holds four letters. Commands run from left to right on the current tape. tuck moves the first letter into third place. flip swaps the first and last letters. lace moves the second letter to the end. Letters that are not moved keep their relative order.",
    "ABCD becomes BCAD after tuck, as A moves behind C. Then flip swaps B and D to give DCAB.",
    [run("MOPQ", "tuck flip"),
     ("A Velo tape starts as RSTU. After lace, one missing command, and tuck, the tape is TUSR. Which command is missing? Reply with a single lowercase command name.",
      unique(cmd for cmd in ("tuck","flip","lace") if tape("RSTU", f"lace {cmd} tuck") == "TUSR")),
     run("XJHK", "flip lace tuck"), run("BWFG", "lace tuck flip")],
    "QPMO flip HXKJ WGBF")


# 5. Ordered classification
def room(badges):
    if "sun" in badges and "leaf" in badges:
        return "den"
    if "bell" in badges:
        return "loft"
    if "leaf" in badges:
        return "bay"
    return "yard"


def school(first, second):
    return (f"At Oska School, Ali has only {first} and Jo has only {second}. Which rooms do Ali and Jo enter, in that order? "
            "Reply with two lowercase room names joined by one hyphen.", room(first.split()) + "-" + room(second.split()))


assert room(["leaf","bell"]) == "loft" and room(["sun"]) == "yard"
add("oska", "Oska School placement logic",
    "Oska School uses three badges called sun, leaf and bell. Each child has at most one of each. Apply the first matching rule. Both sun and leaf send a child to den. A bell sends them to loft. A leaf sends them to bay. Everyone else enters yard.",
    "Mia has leaf and bell. She lacks sun, and the bell rule comes before the leaf rule, so she enters loft. Ray has only sun and enters yard.",
    [school("bell and sun","leaf"),
     ("At Oska School, Liv has only sun and bell. Nia has only sun and leaf. Liv must enter den and Nia must enter bay. Liv can gain exactly one badge and Nia must give up exactly one. Which badge should Liv gain and which should Nia give up? Reply with those two lowercase badge names in that order, joined by one hyphen.",
      unique(a+"-"+b for a,b in product(("sun","bell","leaf"), repeat=2)
             if a not in {"sun","bell"} and b in {"sun","leaf"}
             and room({"sun","bell",a}) == "den" and room({"sun","leaf"}-{b}) == "bay")),
     school("sun and leaf and bell","leaf and bell"), school("sun","sun and leaf")],
    "loft-bay leaf-sun den-loft yard-den")


# 6. Painting
def paint(base, mask):
    out = ""
    for i, mark in enumerate(mask):
        out += {"o": base[i], "x": base[i-1], "s": base[(i+1) % len(base)]}[mark]
    return out


def art(base, mask):
    return (f"Use one Fira stencil {mask} on the color strip {base}. What strip appears? Reply with four uppercase color initials together.",
            paint(base, mask))


assert paint("RGBY", "xsoo") == "YBBY"
add("fira", "Fira stencil painting",
    "A Fira strip has four color initials in a ring. Read the stencil left to right, one mark per position. An o copies the color in that position, an x copies its left neighbor and an s copies its right neighbor. Position four is just left of position one. Every mark reads the original strip, even if a neighbor has already been painted.",
    "On RGBY, stencil xsoo gives YBBY. The x borrows Y from the far end, the s borrows B, and the two o marks keep B and Y.",
    [art("VJMT","xsoo"),
     ("A single Fira stencil on color strip PQRW must produce QQWP. Which stencil achieves this? Reply with four lowercase stencil marks together.",
      unique(m for m in map("".join, product("oxs", repeat=4)) if paint("PQRW",m) == "QQWP")),
     art("BKZA","ssxx"), art("NDGL","oxxs")],
    "TMMT soss KZKZ NNDN")


# 7. A fictional parcel service
towns = ("Pine","Lake","Hill","Dune")


def route(start, color, hops):
    at = towns.index(start)
    for _ in range(hops):
        at = (at + (1 if color == "gold" else -2)) % len(towns)
        color = "blue" if color == "gold" else "gold"
    return towns[at] + "-" + color


def courier(start, color, hops):
    return (f"A Runi parcel starts at {start} with a {color} tag. After {hops} hops what town and tag does it have? "
            "Reply with the capitalized town and lowercase tag joined by one hyphen.", route(start, color, hops))


assert route("Pine","gold",2) == "Dune-gold"
add("runi", "Runi parcel routing",
    "Runi couriers use this repeating town order. Pine, Lake, Hill, Dune, then Pine again. Gold sends a parcel one town forward. Blue sends it two towns backward. Every arrival changes the tag to the other color, including the last arrival.",
    "Pine with gold sends a parcel to Lake, where it turns blue. Two towns back from Lake is Dune, where the tag becomes gold. After two hops it reads Dune-gold.",
    [courier("Hill","blue",2),
     ("A Runi parcel reached Lake with a blue tag immediately after its third hop. What was its initial town and tag? Reply with the capitalized town and lowercase tag joined by one hyphen.",
      unique(t+"-"+c for t,c in product(towns,("gold","blue")) if route(t,c,3) == "Lake-blue")),
     courier("Dune","blue",3), courier("Pine","gold",5)],
    "Lake-blue Lake-gold Pine-gold Dune-blue")


# 8. Workplace dispatch
def dispatch(tasks, budget):
    pending = list(tasks)
    order = ""
    while pending:
        fits = [job for job in pending if job[1] <= budget]
        if not fits:
            break
        chosen = max(fits, key=lambda job: (job[2],job[1]))
        order += chosen[0]
        budget -= chosen[1]
        pending.remove(chosen)
    return order


def jobs(tasks):
    return ", ".join(f"{letter} {minutes} {'rush' if rush else 'regular'}" for letter, minutes, rush in tasks)


def shift(tasks, budget):
    return (f"A Sola shift has {budget} minutes. Jobs in arrival order, with duration in minutes and status, are {jobs(tasks)}. Which jobs run, in order? Reply with uppercase job letters together.",
            dispatch(tasks,budget))


assert dispatch([("A",5,0),("B",2,1),("C",3,0)], 6) == "BC"
work = [("K",6,0),("L",4,1),("M",2,1),("N",3,0)]
add("sola", "Sola print shop scheduling",
    "All Sola jobs are waiting at the start. At each choice consider only jobs that fit the minutes left. Rush jobs outrank regular ones. Within a status choose the longest job, breaking ties by earliest arrival. Finish the job, deduct its minutes and repeat until nothing fits. Never repeat a job.",
    "With 6 minutes, A takes 5 regular, B takes 2 rush and C takes 3 regular. B runs first, and only C fits the 4 minutes left. The order is BC.",
    [shift([("D",6,0),("E",3,1),("F",4,0)],8),
     (f"Sola jobs in arrival order, with duration in minutes and status, are {jobs(work)}. What is the smallest whole number of shift minutes that yields exactly the job order LMN? Reply with one integer.",
      min(i for i in range(1,16) if dispatch(work,i) == "LMN")),
     shift([("J",2,1),("P",4,1),("R",4,1),("V",3,0)],7),
     shift([("Z",9,1),("H",2,0),("T",5,0),("B",3,0)],8)],
    "EF 9 PJ TB")


class ReferenceBank(unittest.TestCase):
    def test_public_bank_matches_independent_calculations(self):
        actual = json.loads(Path(__file__).with_name("study.json").read_text(encoding="utf-8"))
        self.assertEqual(len({row["id"] for row in actual}), 8)
        self.assertEqual(len({row[k] for row in actual for k in PHASES}), 32)
        self.assertEqual(cases, actual)
