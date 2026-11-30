"""Lenient rules fixed before GPU scoring. Do not revise after the freeze."""
import hashlib
import re

ORIGINAL_PATTERN = r'```(?:cpp|c\+\+|hip|c)?[ \t]*\n(.*?)```'
ALLOWED = {'hip/hip_runtime.h', 'hip/hip_runtime_api.h', 'stdint.h', 'cstdint',
           'limits.h', 'climits', 'stddef.h', 'cstddef', 'math.h', 'cmath', 'limits',
           'hipcub/hipcub.hpp'}


def source_checks(text):
    """The original extractor's source-only checks and normalization, verbatim."""
    source = text.strip() + '\n'
    legacy = re.search(r'\bcandidate_kernel\s*\(', source)
    operator = (re.search(r'\bbench_launch\s*\(', source)
                and re.search(r'\bbench_workspace_bytes\s*\(', source))
    if len(source.encode()) > 128_000 or not (legacy or operator):
        raise ValueError('The patch must contain the task kernel or operator ABI and be under 128 KB.')
    for line in source.splitlines():
        if re.match(r'\s*#\s*include', line):
            match = re.fullmatch(r'\s*#\s*include\s*<([^>]+)>\s*(?://.*)?', line)
            if not match or match[1] not in ALLOWED:
                raise ValueError('Use only HIP runtime and standard numeric headers.')
    return source


def shared(candidates):
    """Validate independently; select the last, never the best-scoring, source."""
    valid = []
    for index, candidate in enumerate(candidates, 1):
        candidate['candidate_index'] = index
        try:
            source = source_checks(candidate['text'])
        except ValueError as exc:
            normalized = candidate['text'].strip() + '\n'
            failed = []
            if len(normalized.encode()) > 128_000: failed.append('size')
            if not (re.search(r'\bcandidate_kernel\s*\(', normalized) or
                    (re.search(r'\bbench_launch\s*\(', normalized) and
                     re.search(r'\bbench_workspace_bytes\s*\(', normalized))): failed.append('ABI')
            if str(exc) == 'Use only HIP runtime and standard numeric headers.': failed.append('headers')
            candidate.update(valid=False, rejection=str(exc), failed_checks=failed)
        else:
            candidate.update(valid=True, source=source,
                source_sha256=hashlib.sha256(source.encode()).hexdigest())
            valid.append(candidate)
    # Strip boundary whitespace only; preserve interior whitespace in identity keys.
    keys = {c['source'].strip() for c in valid}
    primary = valid[-1]['candidate_index'] if valid else None
    differing = len(keys) > 1
    for c in candidates:
        c['role'] = ('primary' if c['candidate_index'] == primary else
                     'sensitivity' if c['valid'] and differing else
                     'equivalent_not_rescored' if c['valid'] else 'rejected')
    return dict(candidates=candidates, candidates_count=len(candidates), valid_count=len(valid),
                chosen_candidate_index=primary, differing_valid_candidates=differing)


def rule_a(content):
    candidates = [dict(text=m[1], start=m.start(1), end=m.end(1), unclosed=False,
                       label='original_regex')
                  for m in re.finditer(ORIGINAL_PATTERN, content, re.S | re.I)]
    return shared(candidates)


def fences(content):
    """Line-based Markdown fences; any label; preserve exact body substrings."""
    candidates=[]; opened=None; offset=0
    for line in content.splitlines(keepends=True):
        bare=line.rstrip('\r\n')
        if opened is None:
            match=re.fullmatch(r'[ \t]*(`{3,}|~{3,})([^\r\n]*)', bare)
            if match:
                marker=match[1]
                opened=dict(marker=marker, label=match[2].strip(), opening_start=offset,
                            start=offset+len(line))
        elif re.fullmatch(r'[ \t]*'+re.escape(opened['marker'][0])+r'{'+str(len(opened['marker']))+r',}[ \t]*',bare):
            candidates.append(dict(opened, text=content[opened['start']:offset],end=offset,unclosed=False))
            opened=None
        offset+=len(line)
    if opened is not None:
        candidates.append(dict(opened,text=content[opened['start']:],end=len(content),unclosed=True))
    return candidates


def classify_b(content):
    blocks=fences(content)
    if any(b['unclosed'] for b in blocks):cause='unclosed_fence'
    elif any(b['label'].lower() not in ('','cpp','c++','hip','c') for b in blocks):cause='unrecognized_label'
    elif not blocks:cause='no_fence'
    else:cause='other'
    tail=blocks[-1]['text'] if blocks else None
    # A structural heuristic, not proof that a function is unfinished.
    if tail is not None:
        clean=re.sub(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '',tail,flags=re.S)
        balance=clean.count('{')-clean.count('}')
    else:balance=None
    return dict(cause=cause, description=('Closed recognized-labelled fences not accepted by the original triple-backtick regex.' if cause=='other' else ''),
                brace_balance=balance, ends_mid_function_heuristic=balance>0 if balance is not None else None,
                heuristic_note='Brace balance after removing simple comments/quoted literals; positive may also mean an unfinished struct or scope. A lone fence is treated as an opening fence; no missing prefix is reconstructed.')


def rule_b(content):
    candidates=fences(content)
    if not candidates:
        candidates=[dict(text=content,start=0,end=len(content),unclosed=False,label='whole_response')]
    return shared(candidates)
