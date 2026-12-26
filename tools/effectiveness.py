"""Read-only, per-criterion first-attempt counts from the optional Markdown log."""
from datetime import date
import unicodedata

from academy import identity, number, replay, require

STAGES = ("baseline", "near", "transfer", "followup")


def labels(task):
    keys = set()
    if "item" in task:
        keys.add(("item", identity(task["item"])))
    if "task" in task:
        prompt = " ".join(task["task"].split())
        keys.add(("task", unicodedata.normalize("NFC", prompt).casefold()))
    return keys


def check_probe(event, task, hint, repeat):
    if not event.keys() & {"probe", "rubric", "access", "reasoning", "on", "gap"}:
        return
    require(task.get("item") and task.get("task") and event.get("evidence")
            and event.get("probe") in STAGES and event.get("rubric")
            and event.get("access") in ("closed", "tools", "notes"),
            "A probe needs a task, stable item, evidence, stage, rubric and access condition")
    identity(event["rubric"])
    day = None
    if "on" in event:
        day = date.fromisoformat(event["on"])
        require(day.isoformat() == event["on"] and day <= date.today(),
                "Use the actual observation date in YYYY-MM-DD format")
    if "gap" in event:
        require(day and event["probe"] == "followup"
                and event["gap"] in ("clear", "reviewed", "unknown"),
                "A gap needs a dated followup and a known gap label")
    finding = event.get("finding")
    require(finding in ("yes", "no", "partial", "unknown"), "A probe needs a finding")
    require(event.get("reasoning") in ("verified", "contradicted", "unverified"),
            "Check the reasoning separately from the answer")
    if finding == "yes" and not hint and not repeat:
        require(event["reasoning"] == "verified",
                "A correct answer alone cannot establish independent application")
        outcome = event.get("outcome")
        require(outcome in ("applied", "transfer"), "A pass needs application with reasoning")
        require(event["probe"] != "transfer" or (outcome == "transfer" and event.get("transfer")),
                "Describe the changed constraint and adaptation for transfer")
    return day


def events(reflection):
    """Replay has already removed fenced examples from Reflection."""
    block = None
    for line in reflection + [""]:
        if line.startswith("#") or not line.strip():
            if block:
                yield block
            block = {"op": line[4:]} if line in (
                "### start", "### aid", "### observe", "### judge") else None
        elif block and line.startswith("- "):
            key, sep, value = line[2:].partition(":")
            require(sep and key.lower() not in block, "Verify attempt fields before measuring")
            block[key.lower()] = value.strip()


def observations(record, session, skills, seen):
    """Match the optional log against the canonical skill IDs in each phase."""
    history = []
    header, reflection = replay(record, session, skills, history)
    rows = [{}, {}]
    for skill, stage, row in history:
        rows[stage == "later practice"][skill] = row

    log = [[], []]
    phase = 0
    for event in events(reflection):
        if event["op"] == "judge":
            phase = 1
        else:
            log[phase].append(event)

    for phase, (summaries, entries) in enumerate(zip(rows, log)):
        if phase and "Challenge" in header:
            seen.update(labels({"task": header["Challenge"]}))
        task, hint, repeat = {}, 0, False
        observed, measured, last = set(), set(), {}
        for event in entries:
            if event["op"] == "start":
                task, hint = event, 0
                observed.clear()
                keys = labels(task)
                repeat = bool(keys & seen)
                seen.update(keys)
            elif event["op"] == "aid":
                require(task and not observed, "Verify the order of aid and observations")
                hint = max(hint, number(event.get("hint"), 6, "hint"))
            elif event.get("skill"):
                skill = identity(event["skill"])
                require(skill not in observed, "Duplicate observation for this attempt")
                observed.add(skill)
                if "probe" in event:
                    require(skill in summaries, "Reconcile the probe with its session skill")
                    measured.add(skill)
                # The session row retains the latest meaningful result, even if
                # an unavailable attempt follows it in the same phase.
                level = {"unknown": 0, "recognized": 1, "applied": 2 if hint else 3,
                         "transfer": 4}.get(event.get("outcome"))
                if skill not in last or level:
                    last[skill] = (level, hint)
                yield skill, event, task, hint, repeat
            else:
                require("probe" not in event, "Missing probe skill")
        for skill, row in summaries.items():
            if skill not in last:
                # A handwritten observation interrupts this skill's interval.
                yield skill, {}, {}, 0, False
            elif skill in measured:
                require(last[skill] == (row.level, row.hint),
                        "Reconcile the session level and help with the attempt log")


def record_delay(group, event, key, session, day, prior, latest):
    """Return a new anchor only for a dated, comparable independent success."""
    if not day or group["access"] != "closed":
        return None
    if day < latest:
        group["out_of_order"] += 1
        return None
    if event["probe"] == "followup" and prior:
        previous_key, previous_session, previous_day = prior
        if previous_key == key and previous_session < session and previous_day < day:
            group["delays"].append(dict(session=session, days=(day - previous_day).days,
                                        gap=event.get("gap", "unknown"), finding=event["finding"]))
    if event["finding"] == "yes" and event["probe"] != "baseline":
        return key, session, day
    return None


def report(course, records):
    result = dict(after=course.number - 1, withheld=course.withhold_cues, groups=[])
    if course.withhold_cues:
        return result
    groups = {}
    seen = set()
    anchors = {}
    skills = {}
    latest = {}
    for session, record in enumerate(records, 1):
        for skill, e, task, hint, repeat in observations(record, session, skills, seen):
            prior = anchors.pop(skill, None)
            if "probe" not in e:
                continue
            day = check_probe(e, task, hint, repeat)
            if day:
                latest[skill] = max(day, latest.get(skill, day))
            key = (skill, identity(e["rubric"]), e["access"])
            if key not in groups:
                groups[key] = dict(skill=skill, rubric=key[1], access=key[2],
                                   assisted=0, repeated=0, unknown=0, delays=[], out_of_order=0,
                                   **{k: dict(passed=0, attempted=0) for k in STAGES})
            group = groups[key]
            if repeat:
                group["repeated"] += 1
            elif hint:
                group["assisted"] += 1
            elif (e.get("outcome") == "unknown" or e["finding"] == "unknown"
                  or (e["finding"] == "no" and e.get("reasoning") == "unverified")):
                group["unknown"] += 1
            else:
                count = group[e["probe"]]
                count["attempted"] += 1
                count["passed"] += e["finding"] == "yes"
                anchors[skill] = record_delay(group, e, key, session, day, prior,
                                              latest.get(skill, date.min))
    result["groups"] = list(groups.values())
    for group in result["groups"]:
        # Individual intervals only. Adding them would erase intervening checks.
        group["unrehearsed_days"] = [
            d["days"] for d in group["delays"]
            if d["gap"] == "clear" and d["finding"] == "yes"
        ]
    return result
