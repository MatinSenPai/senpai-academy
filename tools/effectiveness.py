"""Read-only, per-criterion first-attempt counts from the optional Markdown log."""
from datetime import date

from academy import identity, number, prose_lines, require

STAGES = ("baseline", "near", "transfer", "followup")


def labels(task):
    keys = set()
    if "item" in task:
        keys.add(("item", identity(task["item"])))
    if "task" in task:
        keys.add(("task", task["task"].strip()))
    return keys


def check_probe(event, task, hint, repeat):
    if not event.keys() & {"probe", "rubric", "access", "reasoning", "on", "gap"}:
        return
    require(task.get("item") and event.get("probe") in STAGES and event.get("rubric")
            and event.get("access") in ("closed", "tools", "notes"),
            "A probe needs a stable item, stage, rubric and access condition")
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


def events(text):
    """Only explicit attempt headings outside fenced examples count."""
    block = None
    reflection = text.partition("\n## Reflection\n")[2]
    for _, line in prose_lines(reflection.splitlines() + [""]):
        if line.startswith("#") or not line.strip():
            if block:
                yield block
            block = {"op": line[4:]} if line in ("### start", "### aid", "### observe") else None
        elif block and line.startswith("- "):
            key, sep, value = line[2:].partition(": ")
            require(sep and key.lower() not in block, "Verify attempt fields before measuring")
            block[key.lower()] = value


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
    latest = {}
    for session, record in enumerate(records, 1):
        # A Markdown-only session can document practice without a machine log.
        header = record.partition("\n## Reflection\n")[0]
        unlogged = {identity(line[len("## Skill: "):].strip()) for line in header.splitlines()
                    if line.startswith("## Skill: ")}
        task, hint, repeat = {}, 0, False
        for e in events(record):
            if e["op"] == "start":
                task, hint = e, 0
                keys = labels(e)
                repeat = bool(keys & seen)
                seen.update(keys)
            elif e["op"] == "aid":
                hint = max(hint, number(e.get("hint"), 6, "hint"))
            elif e["op"] == "observe":
                # Any intervening work on this skill ends the previous interval.
                skill = identity(e["skill"]) if e.get("skill") else None
                unlogged.discard(skill)
                prior = anchors.pop(skill, None)
                if "probe" not in e:
                    continue
                day = check_probe(e, task, hint, repeat)
                require(skill, "Missing probe skill")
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
                elif e["finding"] == "unknown":
                    group["unknown"] += 1
                else:
                    count = group[e["probe"]]
                    count["attempted"] += 1
                    count["passed"] += e["finding"] == "yes"
                    anchors[skill] = record_delay(group, e, key, session, day, prior, latest.get(skill))
        for skill in unlogged:
            anchors.pop(skill, None)
    result["groups"] = list(groups.values())
    return result
