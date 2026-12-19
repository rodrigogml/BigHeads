"""Valide a fundação e grave documentos somente na árvore curada."""

import argparse
import datetime
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
BASE = Path("docs-tlf/interaction-standards")
STATES = {"adopted", "adjusted", "pending", "n/a"}
CHECK_STATES = {"conforming", "nonconforming", "unverified", "n/a"}
ID = re.compile(r"[a-z0-9]+(?:[.-][a-z0-9]+)*")
SURFACE = re.compile(r"SURF-[A-Z0-9]+(?:-[A-Z0-9]+)*")
VERSION = 23
COMMUNICATION_HEADING = "Comunicação com o usuário"
OWNER = "tlf-sdd-interaction-standards"
ICONOGRAPHY = "iconography.md"
CLARITY_RULE = "messages.clarity"
COMPONENT_STATES = {"confirmed", "planned", "unverified", "n/a"}


def literal_path(root, relative):
    relative = Path(relative)
    if relative.anchor or ".." in relative.parts:
        raise ValueError(f"Caminho inválido: {relative}")
    current = root
    for part in relative.parts:
        current /= part
        try:
            info = current.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"Redirecionamento no destino: {current}")
    if not current.resolve().is_relative_to(root):
        raise ValueError(f"Destino fora do projeto: {relative}")
    return current


def destination(root, name):
    name = Path(name)
    if name.anchor:
        raise ValueError(f"Destino fora da curadoria: {name}")
    return literal_path(root, BASE / name)


def read_optional(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def catalog(version):
    if type(version) is not int or version < 1:
        raise ValueError("Versão de catálogo inválida.")
    path = PACKAGE / "catalog" / f"v{version}.json"
    if not path.is_file():
        raise ValueError(f"Versão de catálogo indisponível: {version}")
    data = json.loads(path.read_text(encoding="utf-8"))
    parent = data.get("extends")
    if parent is None:
        return data
    if type(parent) is not int or not 1 <= parent < version:
        raise ValueError(f"Versão-base inválida para o catálogo {version}.")
    inherited = catalog(parent)
    rules_by_id = {rule["id"]: rule for rule in [*inherited["rules"], *data["rules"]]}
    if "components" in data:
        data["components"] = inherited.get("components", {}) | data["components"]
    return {**inherited, **data, "rules": list(rules_by_id.values())}


def channels(value, ruleset):
    if not isinstance(value, list) or any(not isinstance(x, str) for x in value):
        raise ValueError("Informe uma lista de canais.")
    if len(value) != len(set(value)) or set(value) - set(ruleset["channels"]):
        raise ValueError(f"Canais duplicados ou desconhecidos: {value}")
    return sorted(value)


def section_rows(text, heading):
    section = re.search(rf"(?m)^## {re.escape(heading)}\s*$([\s\S]*?)(?=^## |\Z)", text)
    if section is None:
        return []
    rows = [line.strip() for line in section[1].splitlines() if line.strip().startswith("|")]
    return [[cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip("|"))] for line in rows[2:]]


def adopted_contract(text):
    values = {}
    for row in section_rows(text, "Contrato adotado"):
        if len(row) != 2 or row[0] in values:
            raise ValueError("Tabela do contrato adotado inválida.")
        values[row[0]] = row[1]
    try:
        version = int(values["Versão do catálogo"])
        active = [value.strip() for value in values["Canais"].split(",") if value.strip()]
    except (KeyError, ValueError) as error:
        raise ValueError("Informe a versão e os canais em Contrato adotado.") from error
    return version, active, values.get("Iconografia", "")


def documents_for(ruleset, active):
    files = {"foundation", *ruleset.get("project_documents", [])}
    if active:
        files.add("messages")
        files.update(active)
    return {
        f"{document}.md": [rule for rule in ruleset["rules"] if rule["document"] == document]
        for document in sorted(files)
    }


def component_documents(ruleset, active):
    if "gui" not in active:
        return {}
    return {
        f"components/{slug}.md": [rule for rule in ruleset["rules"] if rule.get("component") == slug]
        for slug in ruleset.get("components", {})
    }


def draft(active, version=VERSION, components=()):
    ruleset = catalog(version)
    active = channels(active, ruleset)
    documents = documents_for(ruleset, active)
    available = component_documents(ruleset, active)
    selected = [f"components/{slug}.md" for slug in components]
    if len(set(selected)) != len(selected) or set(selected) - available.keys():
        raise ValueError("Informe componentes únicos do catálogo adotado e inclua o canal gui.")
    index = ""
    if available:
        lines = [
            "## Contratos de componentes", "",
            "| Contrato |", "|---|",
            *(f'| [{ruleset["components"][Path(name).stem]}]({name}) |' for name in selected),
        ]
        index = "\n".join(lines)
    iconography_reference = "| Iconografia | [Iconografia](iconography.md) |" if ICONOGRAPHY in documents else ""
    iconography_channels = "\n".join(
        f"| {channel} | pending | Confira as superfícies e os artefatos do canal. |" for channel in active
    ) if active else "| N/A | n/a | O projeto declarou ausência de canais de comunicação com usuários. |"
    templates = PACKAGE / "templates"
    usage = ""
    if "gui" in active and version >= 23:
        usage = (templates / "component-usage.md").read_text(encoding="utf-8").rstrip() + "\n\n"

    def render_usage(template):
        return template.replace("{{component_usage}}\n\n", usage)

    out = {}
    for name, rules in documents.items():
        template = render_usage((templates / name).read_text(encoding="utf-8"))
        lines = []
        for rule in rules:
            severity = "required" if rule["required"] else "recommended"
            state = rule.get("initial_state", "adopted")
            recommendation = rule["recommendation"]
            if not active and state == "pending":
                state = "n/a"
                recommendation = "Projeto sem canais de comunicação com usuários."
            lines.append(f'| {rule["id"]} | {state} | {severity} | {recommendation} | {rule["check"]} |')
        out[name] = (template.replace("{{version}}", str(version))
                     .replace("{{channels}}", ", ".join(active))
                     .replace("\n{{iconography_reference}}", f"\n{iconography_reference}" if iconography_reference else "")
                     .replace("{{iconography_channels}}", iconography_channels)
                      .replace("\n{{component_index}}\n\n", f"\n{index}\n\n" if index else "")
                     .replace("{{decisions}}", "\n".join(lines)))
    if selected:
        default_template = (templates / "component.md").read_text(encoding="utf-8")
        for name in selected:
            custom_template = templates / name
            template = custom_template.read_text(encoding="utf-8") if custom_template.is_file() else default_template
            rule_ids = ", ".join(f'`{rule["id"]}`' for rule in available[name])
            out[name] = (render_usage(template).replace("{{title}}", ruleset["components"][Path(name).stem])
                         .replace("{{rule_ids}}", rule_ids))
    return out


def decode(data):
    return data.decode("utf-8-sig")


def accepted_decisions(content, rules):
    expected = {rule["id"] for rule in rules}
    decisions = {}
    for row in section_rows(content, "Decisões"):
        if len(row) != 5:
            raise ValueError("A tabela de decisões exige cinco colunas.")
        code, state, weight, decision, verification = row
        code = code.strip(chr(96))
        if code not in expected or code in decisions:
            raise ValueError(f"Regra desconhecida ou duplicada: {code}")
        if state not in STATES or weight not in {"required", "recommended"}:
            raise ValueError(f"Estado ou obrigatoriedade inválidos: {code}")
        if code.startswith("iconography.") and (weight != "required" or state == "n/a"):
            raise ValueError(f"{code} é obrigatória. Registre exclusões de escopo em Aplicabilidade.")
        if code == CLARITY_RULE and (weight != "required" or state == "n/a"):
            raise ValueError(f"{code} é obrigatória. Registre exclusões na auditoria do recorte.")
        if not decision or not verification:
            raise ValueError(f"Registre a decisão e a verificação de {code}.")
        decisions[code] = {"state": state, "required": weight == "required",
                           "decision": decision, "verification": verification}
    if missing := expected - decisions.keys():
        raise ValueError(f"Regras sem decisão: {', '.join(sorted(missing))}")
    return decisions


def iconography_applicability(content, active):
    expected = set(active) if active else {"N/A"}
    states = {}
    for row in section_rows(content, "Aplicabilidade"):
        if len(row) != 3:
            raise ValueError("A aplicabilidade da iconografia exige canal, estado e justificativa.")
        channel, state, reason = row
        channel, state = (value.strip(chr(96)) for value in (channel, state))
        if (channel not in expected or channel in states or not reason or reason == "-"
                or state not in {"applies", "pending", "n/a"} or (channel == "N/A" and state != "n/a")):
            raise ValueError(f"Aplicabilidade da iconografia inválida para {channel}.")
        states[channel] = state
    if missing := expected - states.keys():
        raise ValueError(f"Declare a aplicabilidade da iconografia em {', '.join(sorted(missing))}.")
    return states


def validate_iconography(content, active):
    states = iconography_applicability(content, active)
    families = set()
    for row in section_rows(content, "Famílias e formatos"):
        if len(row) != 7:
            raise ValueError("A tabela de famílias da iconografia exige sete colunas.")
        family, image_format, grid, variants, archive, style, reference = (value.strip(chr(96)) for value in row)
        if (not ID.fullmatch(family) or family in families or image_format not in {"svg", "png", "mixed"}
                or grid not in {"24", "36"} or any(value in {"", "-"} for value in (style, reference))):
            raise ValueError(f"Família iconográfica inválida: {family}. Use matriz 24 ou 36.")
        if image_format == "svg":
            if (variants, archive) != ("-", "-"):
                raise ValueError(f"Família SVG pura deve declarar '-' nas colunas PNG: {family}.")
        else:
            sizes = [value.strip() for value in variants.split(",")]
            if (archive != "512" or "512" in sizes or len(sizes) != len(set(sizes))
                    or any(not re.fullmatch(r"[1-9][0-9]*", size) for size in sizes)):
                raise ValueError(f"Declare variantes PNG distintas e reserve 512 px para guarda: {family}.")
        families.add(family)

    keys = set()
    applied = {channel for channel, state in states.items() if state == "applies"}
    covered = set()
    for row in section_rows(content, "Inventário"):
        if len(row) != 9:
            raise ValueError("O inventário de iconografia exige nove colunas.")
        key, family, category, meaning, used_in, contexts, asset, state, origin = (value.strip(chr(96)) for value in row)
        affected = {value.strip() for value in used_in.split(",")}
        if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", key) or key.casefold() in keys
                or category not in {"system", "service", "module", "module-function", "state"}
                or not affected <= applied or state not in {"approved", "pending", "text-only"}
                or any(value in {"", "-"} for value in (meaning, contexts, origin))):
            raise ValueError(f"Entrada de iconografia inválida ou duplicada: {key}.")
        if state == "text-only":
            if (family, asset) != ("-", "-"):
                raise ValueError(f"A escolha de texto deve usar '-' para família e ativo: {key}.")
        else:
            if family not in families or not asset or (state == "approved" and asset == "-"):
                raise ValueError(f"Registre a família e a fonte do ícone: {key}.")
            covered.update(affected)
        keys.add(key.casefold())
    if missing := applied - covered:
        raise ValueError(f"Registre os ícones do inventário para {', '.join(sorted(missing))}.")
    return states


def approved_variations(content, name, active, decisions):
    variations = {}
    for row in section_rows(content, "Variações aprovadas"):
        if len(row) != 7:
            raise ValueError("A tabela de variações exige sete colunas.")
        code, channel, surface, weight, decision, check, origin = row
        code, channel, surface = (value.strip(chr(96)) for value in (code, channel, surface))
        key = (channel, surface, code)
        allowed = active if name in {"foundation.md", "messages.md"} else [Path(name).stem]
        if (name == ICONOGRAPHY or code not in decisions or decisions[code]["state"] == "n/a"
                or key in variations or channel not in allowed
                or (surface != "-" and not SURFACE.fullmatch(surface))
                or weight not in {"required", "recommended"} or not all((decision, check, origin))):
            raise ValueError(f"Variação inválida ou duplicada: {key}")
        if code == CLARITY_RULE and weight != "required":
            raise ValueError(f"{code} é obrigatória.")
        variations[key] = {"state": "adjusted", "required": weight == "required",
                           "decision": decision, "verification": check, "origin": origin}
    return variations


def component_index(content, available, decisions):
    relevant = {
        name: {rule["id"] for rule in rules if decisions[rule["id"]]["state"] in {"adopted", "adjusted"}}
        for name, rules in available.items()
    }
    expected = {name: codes for name, codes in relevant.items() if codes}
    links = set()
    for row in section_rows(content, "Contratos de componentes"):
        link = re.fullmatch(r"\[[^\]]+\]\((?:\./)?(components/[a-z0-9-]+\.md)\)", row[0]) if len(row) == 1 else None
        if link is None or link[1] not in expected or link[1] in links:
            raise ValueError("Vínculo de componente inválido, duplicado ou sem decisão adotada em gui.md.")
        links.add(link[1])
    if missing := expected.keys() - links:
        raise ValueError(f"Vincule os contratos de componentes em gui.md: {', '.join(sorted(missing))}")
    return expected


def component_capabilities(content, name, expected):
    capabilities = {}
    covered = set()
    for row in section_rows(content, "Capacidades"):
        if len(row) != 6:
            raise ValueError(f"A tabela de capacidades exige seis colunas: {name}")
        code, capability, state, decision, check, evidence = row
        code, capability, state = (value.strip(chr(96)) for value in (code, capability, state))
        key = (code, capability)
        if (code not in expected or not ID.fullmatch(capability) or key in capabilities
                or state not in COMPONENT_STATES or any(value in {"", "-"} for value in (decision, check, evidence))):
            raise ValueError(f"Capacidade inválida ou duplicada em {name}: {code}/{capability}")
        if state != "n/a":
            covered.add(code)
        capabilities[key] = dict(state=state, decision=decision, verification=check, evidence=evidence)
    if missing := expected - covered:
        raise ValueError(f"Registre as capacidades aplicáveis de {', '.join(sorted(missing))} em {name}.")
    return capabilities


def foundation(root, supplied=None):
    supplied = supplied or {}
    current = read_optional(destination(root, "foundation.md"))
    content = supplied.get("foundation.md")
    if content is None and current is None:
        return None
    version, active, iconography_reference = adopted_contract(content if content is not None else decode(current))
    ruleset = catalog(version)
    active = channels(active, ruleset)
    expected = documents_for(ruleset, active)
    if ICONOGRAPHY in expected and not re.fullmatch(r"\[[^\]]+\]\((?:\./)?iconography\.md\)", iconography_reference):
        raise ValueError("Vincule iconography.md no campo Iconografia de foundation.md.")
    available = component_documents(ruleset, active)
    if unexpected := supplied.keys() - expected.keys() - available.keys():
        raise ValueError(f"Documentos fora do escopo adotado: {', '.join(sorted(unexpected))}")
    records, snapshots, variations = {}, {}, {}
    contracts = {}
    iconography = None

    def contents(name):
        snapshots[name] = read_optional(destination(root, name))
        text = supplied.get(name)
        if text is None:
            if snapshots[name] is None:
                raise ValueError(f"Documento aplicável ausente: {name}")
            text = decode(snapshots[name])
        return text

    for name, rules in expected.items():
        text = contents(name)
        records[name] = accepted_decisions(text, rules)
        variations.update(approved_variations(text, name, active, records[name]))
        if name == ICONOGRAPHY:
            iconography = validate_iconography(text, active)
        if name == "gui.md" and available:
            contracts = component_index(text, available, records[name])
    if inactive := supplied.keys() - expected.keys() - contracts.keys():
        raise ValueError(f"Contratos de componentes fora do escopo adotado: {', '.join(sorted(inactive))}")
    capabilities = {
        name: component_capabilities(contents(name), name, codes) for name, codes in contracts.items()
    }
    return {"version": version, "channels": active, "records": records,
            "snapshots": snapshots, "variations": variations, "iconography": iconography,
            "capabilities": capabilities}


def revision(root):
    ruleset = catalog(VERSION)
    active = ruleset["channels"]
    components = component_documents(ruleset, active)
    optional = {ICONOGRAPHY, *components}
    files = {
        name: read_optional(destination(root, name))
        for name in (*documents_for(ruleset, active), *sorted(components))
    }
    if all(value is None for value in files.values()):
        return None
    digest = hashlib.sha256()
    for name, value in files.items():
        if name in optional and value is None:
            continue
        digest.update(name.encode("utf-8"))
        digest.update(b"-" if value is None else hashlib.sha256(value).digest())
    return digest.hexdigest()


def validate(root):
    current_revision = revision(root)
    try:
        model = foundation(root)
    except ValueError as error:
        return {"status": "invalid", "revision": current_revision, "reason": str(error)}
    if model is None:
        return {"status": "missing", "revision": current_revision}
    return {"status": "valid", "catalog_version": model["version"], "iconography": model["iconography"],
            "channels": model["channels"], "revision": current_revision,
            "artifact_paths": [(BASE / name).as_posix() for name in (*model["records"], *model["capabilities"])],
            "decisions": model["records"],
            "component_capabilities": {
                (BASE / name).as_posix(): [
                    dict(rule_id=code, capability=capability, **item) for (code, capability), item in rules.items()
                ] for name, rules in model["capabilities"].items()
            },
            "variations": [dict(channel=channel, surface=surface, rule_id=code, **rule)
                           for (channel, surface, code), rule in model["variations"].items()]}


def encode(content, previous):
    if previous is None:
        return content.encode("utf-8")
    if b"\r\n" in previous:
        content = content.replace("\r\n", "\n").replace("\n", "\r\n")
    return content.encode("utf-8-sig" if previous.startswith(b"\xef\xbb\xbf") else "utf-8")


def check_curation_owner(existing):
    if existing is None:
        return
    owner = re.search(r"sob curadoria do especialista [^\n]+ \(`([^`]+)`\)", decode(existing))
    if owner and owner[1] != OWNER:
        raise ValueError(f"Curadoria atribuída a outro especialista: {owner[1]}")


def ensure_curation(root):
    file = destination(root, "AGENTS.md")
    existing = read_optional(file)
    if existing is None:
        file.parent.mkdir(parents=True, exist_ok=True)
        try:
            with destination(root, "AGENTS.md").open("xb") as stream:
                stream.write((PACKAGE / "templates/AGENTS.md").read_bytes())
            return
        except FileExistsError:
            existing = destination(root, "AGENTS.md").read_bytes()
    check_curation_owner(existing)


def replace_file(root, name, data, previous):
    target = destination(root, name)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(data)
        if read_optional(destination(root, name)) != previous:
            raise ValueError(f"Arquivo alterado durante a gravação: {name}")
        if previous is None:
            os.link(temporary, target)
        else:
            os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def publish(root, payload):
    if not isinstance(payload, dict) or set(payload) != {"documents", "expected_revision"}:
        raise ValueError("Informe somente documents e expected_revision.")
    supplied = payload["documents"]
    ruleset = catalog(VERSION)
    active = ruleset["channels"]
    allowed = documents_for(ruleset, active) | component_documents(ruleset, active)
    if not isinstance(supplied, dict) or not supplied or not all(
        name in allowed and isinstance(body, str) for name, body in supplied.items()
    ):
        raise ValueError("Envie apenas os documentos canônicos em texto Markdown.")
    if payload["expected_revision"] != revision(root):
        raise ValueError("A fundação foi alterada. Releia e concilie as decisões.")
    candidate = foundation(root, supplied)
    if candidate is None:
        raise ValueError("A primeira gravação exige foundation.md.")
    if candidate["version"] != VERSION:
        raise ValueError(f"A publicação exige o catálogo v{VERSION} e os documentos correspondentes.")
    destination(root, "AGENTS.md")
    for name in supplied:
        destination(root, name)
    if supplied.keys() & candidate["capabilities"].keys():
        check_curation_owner(read_optional(destination(root, "components/AGENTS.md")))
    if payload["expected_revision"] != revision(root):
        raise ValueError("A fundação foi alterada. Releia e concilie as decisões.")
    written = {}
    ensure_curation(root)
    try:
        for name in sorted(supplied, key=lambda name: (name == "foundation.md", name == "gui.md")):
            previous = candidate["snapshots"][name]
            data = encode(supplied[name], previous)
            if previous != data:
                replace_file(root, name, data, previous)
                written[name] = (previous, data)
    except (OSError, ValueError):
        for name, (previous, data) in reversed(written.items()):
            path = destination(root, name)
            if read_optional(path) != data:
                continue
            if previous is None:
                path.unlink()
            else:
                replace_file(root, name, previous, data)
        raise
    return validate(root)


def channel_iconography(model, channel):
    if model["iconography"] is None:
        return {}
    applicability = model["iconography"][channel]
    decisions = model["records"][ICONOGRAPHY]
    if applicability == "applies":
        return decisions
    scope = decisions["iconography.scope"]
    if applicability == "pending":
        scope = {**scope, "state": "pending"}
    return {"iconography.scope": scope}


def gate(root, plan_path, adoption=False):
    plan = literal_path(root, plan_path).read_text(encoding="utf-8-sig")
    ruleset = catalog(VERSION)
    tracked = {}
    rows = section_rows(plan, COMMUNICATION_HEADING)
    if not rows and re.search(rf"(?m)^## {COMMUNICATION_HEADING}[ \t]*$", plan):
        raise ValueError("Preencha a tabela de comunicação com os canais do recorte ou justifique N/A.")
    for row in rows:
        if len(row) != 3:
            raise ValueError("Use Canal, Situação e Recorte na tabela de comunicação.")
        channel, state, scope = row
        channel, state = channel.strip(chr(96)), state.strip(chr(96))
        if channel == "N/A" and state == "N/A" and scope:
            if len(rows) != 1:
                raise ValueError("Use N/A apenas quando o recorte inteiro estiver fora do escopo de comunicação.")
            continue
        if channel not in ruleset["channels"] or state not in {"NEW", "EXISTING"} or not scope or channel in tracked:
            raise ValueError(f"Canal ou situação inválidos no plano: {row}")
        tracked[channel] = state
    if not tracked and not (adoption and rows):
        return {"blocked": False, "issues": [], "legacy_channels": [], "foundation_path": None,
                "iconography_path": None}
    problem = None
    try:
        model = foundation(root)
    except ValueError as error:
        problem = str(error)
        model = None
    active = set(model["channels"] if model else [])
    issues, legacy = [], []
    iconography_path = (BASE / ICONOGRAPHY).as_posix() if model and model["iconography"] is not None else None
    if (model is None or model["version"] < VERSION) and (adoption or (model and "NEW" in tracked.values())):
        issues.append(f"Atualize a fundação para o catálogo v{VERSION} e complete as decisões aplicáveis."
                      + (f" {problem}" if problem and not tracked else ""))
    for channel, state in tracked.items():
        if channel not in active:
            if adoption or state == "NEW" or problem:
                issues.append(f"Fundação necessária para {channel}." + (f" {problem}" if problem else ""))
            else:
                legacy.append(channel)
        else:
            issues.extend(f"Decisão de iconografia pendente em {channel}: {code}."
                          for code, rule in channel_iconography(model, channel).items()
                          if rule["state"] == "pending")
    if model and active.intersection(tracked):
        for name, decisions in model["records"].items():
            if name not in {"foundation.md", "messages.md"} and Path(name).stem not in tracked:
                continue
            issues.extend(f"Decisão obrigatória pendente: {code}." for code, rule in decisions.items()
                          if rule["required"] and rule["state"] == "pending")
    return {"blocked": bool(issues), "issues": issues, "legacy_channels": legacy,
            "foundation_path": (BASE / "foundation.md").as_posix() if model else None,
            "iconography_path": iconography_path}


def audit(root, payload, save):
    allowed = {"scope", "channels", "surfaces", "checks", "legacy_rules", "attachments", "task_id", "require_clarity"}
    if not isinstance(payload, dict) or set(payload) - allowed:
        raise ValueError("A auditoria recebeu campos desconhecidos.")
    scope = payload["scope"]
    if not isinstance(scope, str) or not scope.strip() or not isinstance(payload["checks"], list):
        raise ValueError("Informe o escopo da auditoria e a lista de verificações.")
    task_id = payload.get("task_id")
    if task_id is not None and (not isinstance(task_id, str) or not task_id.strip()):
        raise ValueError("Informe um identificador de tarefa válido.")
    require_clarity = payload.get("require_clarity", False)
    if type(require_clarity) is not bool:
        raise ValueError("Informe require_clarity como booleano.")
    ruleset = catalog(VERSION)
    active = channels(payload["channels"], ruleset)
    surfaces = payload.get("surfaces", {})
    if not isinstance(surfaces, dict):
        raise ValueError("Informe as superfícies por canal.")
    for channel, values in surfaces.items():
        if (channel not in active or not isinstance(values, list) or not values
                or any(not isinstance(value, str) or not SURFACE.fullmatch(value) for value in values)
                or len(set(values)) != len(values)):
            raise ValueError(f"Superfícies inválidas para {channel}.")
    model = foundation(root)
    adopted = set(model["channels"] if model else [])
    effective = {}
    capabilities = {}
    if model and "gui" in active:
        for component in model["capabilities"].values():
            for (code, capability), item in component.items():
                capabilities.setdefault(code, {})[capability] = item
    for channel in active:
        if channel in adopted:
            records = model["records"]
            decisions = {**records["foundation.md"], **records["messages.md"], **records[f"{channel}.md"],
                         **channel_iconography(model, channel)}
            for code, item in decisions.items():
                if item["state"] == "n/a":
                    continue
                by_channel = model["variations"].get((channel, "-", code), item)
                for surface in surfaces.get(channel, ["-"]):
                    rule = model["variations"].get((channel, surface, code), by_channel)
                    if code in capabilities:
                        for capability, detail in capabilities[code].items():
                            if detail["state"] != "n/a":
                                verification = rule["verification"] if rule is not item else detail["verification"]
                                effective[channel, surface, code, capability] = {**rule, "verification": verification}
                    else:
                        effective[channel, surface, code, "-"] = rule
    clarity_fallback = set()
    if require_clarity:
        clarity = next(rule for rule in ruleset["rules"] if rule["id"] == CLARITY_RULE)
        fallback = {"state": "adopted", "required": True, "verification": clarity["check"]}
        for channel in active:
            for surface in surfaces.get(channel, ["-"]):
                key = (channel, surface, CLARITY_RULE, "-")
                if key not in effective:
                    effective[key] = fallback
                    clarity_fallback.add(channel)
    for rule in payload.get("legacy_rules", []):
        channel, code = rule["channel"], rule["rule_id"]
        if (channel not in active or channel in adopted or not ID.fullmatch(code)
                or type(rule["required"]) is not bool or not rule["location"].strip()
                or (channel, "-", code, "-") in effective):
            raise ValueError(f"Regra legada inválida: {channel}/{code}")
        effective[channel, "-", code, "-"] = {"state": "adopted", "required": rule["required"],
                                              "verification": f'Consulte o contrato {rule["location"]}.'}
    checks = {}
    for check in payload["checks"]:
        capability = check.get("capability", "-")
        if not isinstance(capability, str):
            raise ValueError("Informe o ID da capacidade como texto.")
        key = (check["channel"], check.get("surface", "-"), check["rule_id"], capability)
        if (key not in effective or key in checks or check["state"] not in CHECK_STATES
                or not check["location"].strip() or not check["evidence"].strip()):
            raise ValueError(f"Verificação inválida ou duplicada: {key}")
        if require_clarity and check["rule_id"] == CLARITY_RULE and check["state"] == "n/a":
            raise ValueError(f"{CLARITY_RULE} se aplica aos textos alterados no recorte: {key}")
        checks[key] = check
    findings = []
    for (channel, surface, code, capability), rule in sorted(effective.items()):
        check = checks.get((channel, surface, code, capability), {})
        state = check.get("state", "unverified")
        evidence = check.get("evidence", "Evidência de conformidade ausente.")
        if rule["state"] == "pending" and state != "n/a":
            state = "unverified"
            evidence = f"A decisão de interação está pendente. {evidence}"
        if state in {"nonconforming", "unverified"}:
            finding = {"rule_id": code, "channel": channel, "state": state,
                       "location": check.get("location", scope) + (f" — {surface}" if surface != "-" else ""),
                       "evidence": evidence,
                       "recommendation": check.get("recommendation") or rule["verification"],
                       "blocking": rule["required"]}
            if capability != "-":
                finding["capability"] = capability
            findings.append(finding)
    legacy = sorted(set(active) - adopted)
    blockers = sum(finding["blocking"] for finding in findings)
    report = ["# Auditoria de interação", "", scope, ""]
    if task_id:
        report.extend([f"Tarefa `{task_id}`.", ""])
    report.extend([f"Bloqueios encontrados: {blockers}.", ""])
    if clarity_fallback:
        report.extend([f"`{CLARITY_RULE}` segue o catálogo v{VERSION} em {', '.join(sorted(clarity_fallback))} "
                       "por ausência de decisão aplicável na fundação.", ""])
    if legacy:
        report.extend([f"Canais sem fundação adotada: {', '.join(legacy)}.", ""])
        for channel in legacy:
            references = [rule["location"] for rule in payload.get("legacy_rules", []) if rule["channel"] == channel]
            if references:
                report.append(f"- {channel} · Contratos examinados: {', '.join(sorted(set(references)))}.")
            else:
                report.append(f"- {channel} · O recorte ficou sem contrato aprovado de referência.")
        report.append("")
    for finding in findings:
        impact = "Bloqueio" if finding["blocking"] else "Recomendação"
        title = f"{finding['rule_id']} — {finding['channel']}"
        if "capability" in finding:
            title += f" — {finding['capability']}"
        report.extend([f"## {title}", "",
                       f"{impact} · `{finding['state']}`", "",
                       f"{finding['location']} — {finding['evidence']}", "", finding["recommendation"], ""])
    if checks:
        report.extend(["## Verificações examinadas", ""])
        for (channel, surface, code, capability), check in sorted(checks.items()):
            label = f"{channel}/{surface}/{code}"
            if capability != "-":
                label += f"/{capability}"
            report.append(f"- {label} — {check['state']} — {check['location']} — {check['evidence']}")
        report.append("")
    attachments = payload.get("attachments", [])
    if attachments and not save:
        raise ValueError("A cópia de evidências exige uma auditoria salva.")
    sources = []
    for index, name in enumerate(attachments, start=1):
        source = literal_path(root, name)
        if not source.is_file():
            raise ValueError(f"Evidência ausente: {name}")
        sources.append((f"evidence/{index:02d}-{source.name}", source.read_bytes()))
    if sources:
        report.extend(["## Evidências copiadas", ""])
        report.extend(f"- {name}" for name, _ in sources)
        report.append("")
    markdown = "\n".join(report)
    path = save_audit(root, markdown, sources) if save else None
    return {"audit_report": markdown, "findings": findings, "blocking_count": blockers, "report_path": path}


def save_audit(root, report, sources):
    parent = destination(root, "audits")
    destination(root, "AGENTS.md")
    prefix = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S")
    for index in range(1, 100):
        name = f"audits/{prefix}-{index:02d}"
        directory = destination(root, name)
        entries = [(f"{name}/{relative}", data) for relative, data in sources]
        report_name = f"{name}/report.md"
        entries.append((report_name, report.encode("utf-8")))
        if directory.exists():
            continue
        for relative, _ in entries:
            destination(root, relative)
        ensure_curation(root)
        parent.mkdir(parents=True, exist_ok=True)
        try:
            destination(root, name).mkdir()
        except FileExistsError:
            continue
        written = []
        try:
            for relative, data in entries:
                replace_file(root, relative, data, None)
                written.append(relative)
        except (OSError, ValueError):
            for relative in reversed(written):
                destination(root, relative).unlink(missing_ok=True)
            evidence = destination(root, f"{name}/evidence")
            if evidence.is_dir():
                evidence.rmdir()
            destination(root, name).rmdir()
            raise
        return (BASE / report_name).as_posix()
    raise ValueError("Não foi possível reservar um diretório de auditoria.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("draft", "validate", "publish", "gate", "audit"))
    parser.add_argument("project_root", type=Path)
    parser.add_argument("--channels", nargs="*", default=[])
    parser.add_argument("--catalog-version", type=int, default=VERSION)
    parser.add_argument("--components", nargs="*", default=[])
    parser.add_argument("--plan")
    parser.add_argument("--adoption", action="store_true")
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    root = args.project_root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("project_root precisa ser um diretório.")
    if args.command == "draft":
        result = draft(args.channels, args.catalog_version, args.components)
    elif args.command == "validate":
        result = validate(root)
    elif args.command == "publish":
        result = publish(root, json.loads(sys.stdin.buffer.read().decode("utf-8-sig")))
    elif args.command == "gate":
        if not args.plan:
            parser.error("gate exige --plan relativo à raiz")
        result = gate(root, args.plan, args.adoption)
    else:
        result = audit(root, json.loads(sys.stdin.buffer.read().decode("utf-8-sig")), args.save)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
        print(f"interaction-standards: {exc}", file=sys.stderr)
        sys.exit(1)
