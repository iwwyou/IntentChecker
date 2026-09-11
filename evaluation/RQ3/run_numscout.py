"""
RQ3: Run NumScout on all 75 cases.

NumScout analyzes single .sol files via symbolic execution on bytecode.
- NumScout cases: use original single-file contracts directly
- Web3Bugs cases: flatten via hardhat, then analyze

Requires (installed by setup_rq3_tools.sh):
  - NumScout tree at evaluation/RQ3/tools/numscout/ with its own venv
Requires on the host:
  - solc binaries installed via solc-select (default: ~/.solc-select/artifacts,
    override with $SOLC_ARTIFACTS)
  - Web3Bugs contracts dir (default: evaluation/RQ3/web3bugs/contracts if the
    setup script was run with the ``web3bugs`` target, otherwise ~/Web3Bugs/contracts;
    override with $WEB3BUGS_CONTRACTS)
"""

import csv
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent.resolve()
PROJECT_ROOT = SCRIPT_DIR.parent.parent
IS_WINDOWS = platform.system() == "Windows"


def _tool_venv_python(tool_dir: Path) -> Path:
    candidates = [
        tool_dir / "venv" / "Scripts" / "python.exe",
        tool_dir / "venv" / "bin" / "python",
    ]
    for c in candidates:
        if c.exists():
            return c
    return candidates[0]


def _default_solc_artifacts() -> Path:
    """Return the conventional solc-select artifacts directory for the host."""
    return Path.home() / ".solc-select" / "artifacts"


def _default_web3bugs_contracts() -> Path:
    """Prefer the in-repo Web3Bugs clone (installed by setup_rq3_tools.sh web3bugs)."""
    in_repo = SCRIPT_DIR / "web3bugs" / "contracts"
    if in_repo.exists():
        return in_repo
    return Path.home() / "Web3Bugs" / "contracts"


def _which(name: str) -> str:
    """Cross-platform executable lookup. On Windows, also tries the .cmd variant
    (npm installs npx as npx.cmd). Returns a command string suitable for subprocess."""
    hit = shutil.which(name)
    if hit:
        return hit
    if IS_WINDOWS:
        hit = shutil.which(name + ".cmd")
        if hit:
            return hit
    return name  # fall through; subprocess will error with a clear message


NUMSCOUT_DIR = SCRIPT_DIR / "tools" / "numscout"
NUMSCOUT_VENV_PYTHON = _tool_venv_python(NUMSCOUT_DIR)
SOLC_ARTIFACTS = Path(os.environ.get("SOLC_ARTIFACTS", str(_default_solc_artifacts())))
WEB3BUGS_DIR = Path(os.environ.get("WEB3BUGS_CONTRACTS", str(_default_web3bugs_contracts())))
NPX = _which("npx")
CASE_MAPPING = SCRIPT_DIR / "case_mapping.csv"
OUTPUT_DIR = SCRIPT_DIR / "outputs" / "numscout"
WORK_DIR = SCRIPT_DIR / "workdir_numscout"
GLOBAL_TIMEOUT = 1200  # seconds

# Buckets a raw per-case status string into one of four outcomes for RQ3
# reporting: a timeout or a tool-side "unsupported" limitation (can't
# compile/link/flatten the input) is NOT a detection failure, so latency
# and detection-coverage numbers should only be computed over "completed"
# runs -- see rq3_comparison.py.
_UNSUPPORTED_STATUSES = {"solc_missing", "file_not_found", "flatten_failed",
                          "compile_error", "external_library_linking", "abstract_target"}


def _classify_outcome(status: str) -> str:
    if status in ("ok", "ok_patched"):
        return "completed"
    if status == "timeout":
        return "timeout"
    if status in _UNSUPPORTED_STATUSES:
        return "unsupported"
    return "failed"


def _find_solc_binary(version: str) -> Path | None:
    """Locate the versioned solc binary inside $SOLC_ARTIFACTS/solc-<version>/.

    solc-select stores the binary with different naming conventions per OS:
      Linux/Mac: solc-<version>
      Windows:   solc-<version>.exe
    """
    root = SOLC_ARTIFACTS / f"solc-{version}"
    candidates = [root / f"solc-{version}.exe", root / f"solc-{version}"]
    for c in candidates:
        if c.exists():
            return c
    return None


def switch_solc(version: str):
    """Make NumScout pick up the requested solc version.

    Strategy:
      1. Try `solc-select use <version>` (preferred, portable).
      2. Mirror the solc binary into the NumScout venv AND into the
         host Python's ``Scripts`` directory (Windows only). On Windows,
         CreateProcess does NOT respect PATH overrides for executable
         lookup — it searches the calling process's application
         directory first, which for sub-subprocesses launched by
         crytic-compile resolves to the host Python install. Mirroring
         solc.exe there is the only reliable way to make CryticCompile
         pick up the right version.
      3. Extra mirror targets can be appended via SOLC_COPY_TARGETS
         (pathsep-separated absolute paths).
    """
    solc_bin = _find_solc_binary(version)
    if solc_bin is None:
        print(
            f"  [ERROR] solc {version} not found under {SOLC_ARTIFACTS}. "
            f"Run `solc-select install {version}` or set SOLC_ARTIFACTS."
        )
        return False

    # (1) solc-select use — portable and what NumScout expects.
    solc_select = shutil.which("solc-select")
    if solc_select:
        try:
            subprocess.run(
                [solc_select, "use", version], check=False, capture_output=True
            )
        except Exception as e:
            print(f"  [WARN] solc-select use {version} failed: {e}")

    # (2) Mirror into the tool venv's bin/Scripts directory.
    venv_root = NUMSCOUT_DIR / "venv"
    if IS_WINDOWS:
        bin_name = "solc.exe"
        targets = [venv_root / "Scripts" / bin_name]
        # Also mirror into the host Python's Scripts dir, which is what
        # CreateProcess resolves to first when crytic-compile spawns a
        # nested subprocess.
        import sysconfig
        host_scripts = Path(sysconfig.get_path("scripts"))
        targets.append(host_scripts / bin_name)
    else:
        bin_name = "solc"
        targets = [venv_root / "bin" / bin_name]
    extra = os.environ.get("SOLC_COPY_TARGETS", "")
    if extra:
        for p in extra.split(os.pathsep):
            p = p.strip()
            if p:
                targets.append(Path(p))
    for t in targets:
        try:
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(solc_bin, t)
            if not IS_WINDOWS:
                t.chmod(0o755)
        except Exception as e:
            print(f"  [WARN] Failed to copy solc to {t}: {e}")
    print(f"  solc -> {version}")
    return True


def _run_killable(cmd, cwd, timeout, env):
    """subprocess.run() with a timeout that actually kills the process tree.

    On Windows, ``shell=True`` makes Python spawn cmd.exe, which in turn
    spawns npx.cmd -> node.exe. subprocess's own timeout handling only kills
    the immediate cmd.exe child; the node.exe grandchild is left running and
    keeps the stdout/stderr pipes open, so the follow-up ``communicate()``
    call (retried without a timeout) blocks forever instead of returning
    once the 180s timeout fires. Killing the whole tree by PID via
    ``taskkill /T`` (Windows) avoids that hang.
    """
    proc = subprocess.Popen(
        cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        env=env, shell=True,
    )
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
        return subprocess.CompletedProcess(cmd, proc.returncode, stdout, stderr)
    except subprocess.TimeoutExpired:
        if IS_WINDOWS:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                            capture_output=True)
        else:
            import signal
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except Exception:
                proc.kill()
        stdout, stderr = proc.communicate()  # pipes now closed; returns immediately
        return subprocess.CompletedProcess(cmd, -1, stdout, stderr)


def _downgrade_natspec(content: str) -> str:
    """Turn NatSpec doc-comment markers into plain comments.

    solc's CLI (unlike hardhat's default compile step) parses and validates
    every ``///`` / ``/**`` doc comment regardless of whether NatSpec output
    is requested, and rejects real-world files whose doc comments are
    slightly malformed (e.g. a ``@dev`` tag on a struct field, or a
    ``@return`` tag whose name doesn't match the actual return parameter --
    both observed on this benchmark's own flattened files even though the
    project compiles cleanly under hardhat). Downgrading ``///`` to ``//``
    and ``/**`` to ``/*`` keeps the comment (and all real code) intact while
    turning off NatSpec validation entirely.
    """
    content = content.replace("/**", "/*")
    lines = content.splitlines(keepends=True)
    return "".join(l.replace("///", "//", 1) if l.lstrip().startswith("///") else l for l in lines)


def flatten_sol(contest_number: str, project_root: str, target_sol: str, solc_version: str,
                 cid: str) -> str:
    """Flatten a multi-file Solidity project into a single .sol file.

    ``cid`` (the RQ3 case_id) keys every intermediate file this function writes.
    Several distinct cases target the very same source file (e.g. the three
    ConcentratedLiquidityPool mint/burn cases, or an ``annotated`` case and its
    ``not_detectable`` sibling that share a contract like 29/trident's
    HybridPool) -- keying by ``Path(target_sol).stem``/basename alone let a
    later case's flatten silently reuse or race with an earlier case's leftover
    file in the shared WORK_DIR, which reproduced as a case that passed on one
    run but hit a spurious ``compile_error`` on a later run once its same-file
    sibling had also been processed.
    """
    web3bugs_project = WEB3BUGS_DIR / project_root
    # Derive relative path of target .sol within the project
    # target_sol format: "45/contracts/market/UToken.sol"
    # project_root format: "45"
    # Remove project_root prefix (not just contest_number) to get the path relative to CWD
    if project_root and target_sol.startswith(project_root + "/"):
        rel_sol = target_sol[len(project_root) + 1:]
    elif contest_number and target_sol.startswith(contest_number + "/"):
        rel_sol = target_sol[len(contest_number) + 1:]
    else:
        rel_sol = target_sol

    flat_file = WORK_DIR / f"{cid}_{Path(target_sol).stem}_flat.sol"

    env = os.environ.copy()
    dummy_vars = {
        "INFURA_ID": "dummy", "INFURA_KEY": "dummy", "INFURA_API_KEY": "dummy",
        "ALCHEMY_API_KEY": "dummy", "ALCHEMY_KEY": "dummy", "ALCHEMY_URL": "https://dummy",
        "MNEMONIC": "test test test test test test test test test test test junk",
        "MNEMONIC_TEST": "test test test test test test test test test test test junk",
        "PRIVATE_KEY": "0x0000000000000000000000000000000000000000000000000000000000000001",
        "DEPLOYER_PRIVATE_KEY": "0x0000000000000000000000000000000000000000000000000000000000000001",
        "ETHERSCAN_API_KEY": "dummy", "COINMARKETCAP_API_KEY": "dummy",
        "DEV": "0x0000000000000000000000000000000000000000000000000000000000000001",
        "DEV_BOT": "0x0000000000000000000000000000000000000000000000000000000000000001",
        "REF": "0x0000000000000000000000000000000000000000000000000000000000000001",
        "kovan": "https://kovan.infura.io/v3/dummy",
        "PYTHONUTF8": "1",
    }
    env.update(dummy_vars)

    def _dedupe(content: str) -> str:
        """Remove duplicate SPDX/pragma lines and duplicate top-level declarations."""
        import re
        lines = content.splitlines(keepends=True)
        seen_spdx = False
        seen_pragma = False
        seen_experimental: set[str] = set()
        out = []
        for l in lines:
            if "SPDX-License" in l:
                if seen_spdx:
                    continue
                seen_spdx = True
            if l.strip().startswith("pragma solidity"):
                if seen_pragma:
                    continue
                seen_pragma = True
            # `pragma experimental ABIEncoderV2;` (or other experimental features)
            # repeated verbatim across multiple merged files is a hard solc error
            # ("Duplicate experimental feature name"), unlike ordinary duplicate
            # declarations below which only fail when the *names* collide -- so
            # any repeat of the exact same experimental-pragma text must be
            # dropped, keeping only its first occurrence.
            stripped_l = l.strip()
            if stripped_l.startswith("pragma experimental"):
                if stripped_l in seen_experimental:
                    continue
                seen_experimental.add(stripped_l)
            out.append(l)
        text = "".join(out)

        # Dedupe top-level contract/library/interface/abstract contract/struct/enum
        # definitions by tracking brace depth and removing repeat blocks with the
        # same name+kind. File-level structs/enums (declared outside any contract,
        # e.g. a shared type imported by multiple merged files) hit real duplicate-
        # declaration compile errors from sol-merger's cyclic-dependency fallback
        # just like contracts/libraries do, so they need the same treatment.
        decl_re = re.compile(
            r'^(abstract\s+contract|contract|library|interface|struct|enum)\s+(\w+)',
            re.MULTILINE,
        )
        seen_decls = set()
        result_chars = []
        i = 0
        n = len(text)
        while i < n:
            m = decl_re.search(text, i)
            if not m:
                result_chars.append(text[i:])
                break
            result_chars.append(text[i:m.start()])
            kind = m.group(1).replace("abstract contract", "contract").strip()
            name = m.group(2)
            key = (kind, name)
            # Find the matching open brace then walk to close
            j = text.find("{", m.end())
            if j == -1:
                result_chars.append(text[m.start():])
                break
            depth = 1
            k = j + 1
            while k < n and depth > 0:
                ch = text[k]
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                k += 1
            block_end = k
            if key in seen_decls:
                # Skip duplicate block
                pass
            else:
                seen_decls.add(key)
                result_chars.append(text[m.start():block_end])
            i = block_end
        return "".join(result_chars)

    def _topo_reorder(text: str) -> str:
        """Reorder top-level contract/interface blocks so every base contract
        or interface is textually defined before anything that inherits from
        it (solc rejects a flattened file otherwise: "Definition of base has
        to precede definition of derived contract").

        hardhat flatten already emits blocks in dependency order, so this is a
        no-op there; the sol-merger fallback (used on cyclic-dependency
        projects hardhat can't flatten) does not guarantee this, and produced
        a genuine ordering violation for web3bugs_34_H_01's PrizeDistributor
        (inherits IPrizeDistributor, defined ~160 lines later in sol-merger's
        output). Only contract/interface/abstract-contract blocks participate
        -- structs/enums/libraries have no textual-order requirement in
        Solidity and are left exactly where they are to avoid disturbing
        unrelated content.
        """
        import re
        # Same decl-matching approach as _dedupe (match kind+name only, then
        # locate the brace by scanning forward) so this tolerates whatever
        # formatting quirks a real flatten output throws at it -- a stricter
        # single regex covering the whole "kind name is Base1, Base2 {"
        # header would silently fail to find the brace-open on any inheritance
        # list broken across lines or followed by an inline comment, and a
        # missed block just gets glued into a neighboring block's text
        # instead of being reordered.
        decl_re = re.compile(
            r'^(abstract\s+contract|contract|library|interface|struct|enum)\s+(\w+)',
            re.MULTILINE,
        )
        is_re = re.compile(r'^\s*is\s+([^\{]+)', re.DOTALL)
        blocks = []  # (start, end, kind, name, bases)
        i = 0
        n = len(text)
        while i < n:
            m = decl_re.search(text, i)
            if not m:
                break
            kind = m.group(1).replace("abstract contract", "contract").strip()
            name = m.group(2)
            j = text.find("{", m.end())
            if j == -1:
                break
            between = text[m.end():j]
            is_m = is_re.match(between)
            bases_raw = is_m.group(1) if is_m else ""
            bases = [b.strip().split("(")[0].strip()
                     for b in bases_raw.split(",") if b.strip()]
            depth = 1
            k = j + 1
            while k < n and depth > 0:
                if text[k] == "{":
                    depth += 1
                elif text[k] == "}":
                    depth -= 1
                k += 1
            blocks.append({"start": m.start(), "end": k, "kind": kind,
                            "name": name, "bases": bases})
            i = k

        if not blocks:
            return text

        # Reorderable = contract/interface blocks with an "is" clause pointing
        # at another block defined in this same file.
        names = {b["name"] for b in blocks}
        for b in blocks:
            b["deps"] = [dep for dep in b["bases"]
                         if dep in names and b["kind"] in ("contract", "interface")]

        # Kahn's algorithm, always picking the lowest-original-index ready
        # node so output stays as close to the original order as possible.
        indeg = {idx: len(b["deps"]) for idx, b in enumerate(blocks)}
        name_to_idx = {b["name"]: idx for idx, b in enumerate(blocks)}
        dependents = {idx: [] for idx in range(len(blocks))}
        for idx, b in enumerate(blocks):
            for dep in b["deps"]:
                dependents[name_to_idx[dep]].append(idx)

        ready = sorted(idx for idx, d in indeg.items() if d == 0)
        order = []
        while ready:
            idx = ready.pop(0)
            order.append(idx)
            for dep_idx in sorted(dependents[idx]):
                indeg[dep_idx] -= 1
                if indeg[dep_idx] == 0:
                    ready.append(dep_idx)
                    ready.sort()

        if len(order) != len(blocks):
            # Cycle (or a base defined outside any parsed block) -- bail out
            # rather than risk silently dropping content.
            print("  [WARN] topo-reorder: dependency cycle detected, "
                  "leaving flatten order unchanged")
            return text
        if order == list(range(len(blocks))):
            return text  # already in dependency order, nothing to do

        # Rebuild: text before the first block, each block's own [start,end)
        # slice (its chunk includes leading blank-line/comment padding via the
        # original inter-block gaps being left with the block that FOLLOWS
        # it in the new order's own original slice -- see per-block "pre" below),
        # then any trailing text after the last block.
        pieces = [text[:blocks[0]["start"]]]
        for pos, idx in enumerate(order):
            b = blocks[idx]
            prev_end = blocks[idx - 1]["end"] if idx > 0 else blocks[0]["start"]
            pieces.append(text[prev_end:b["start"]] if idx > 0 else "")
            pieces.append(text[b["start"]:b["end"]])
        pieces.append(text[blocks[-1]["end"]:])
        print(f"  [INFO] topo-reordered {len(blocks)} top-level blocks to "
              f"satisfy base-before-derived ordering")
        return "".join(pieces)

    # Try hardhat flatten first
    try:
        result = _run_killable(
            [NPX, "hardhat", "flatten", rel_sol],
            cwd=str(web3bugs_project), timeout=180, env=env,
        )
        if result.returncode == 0 and len(result.stdout) > 100:
            content = result.stdout.decode("utf-8", errors="replace")
            # Some projects' hardhat.config.js load plugins (e.g. hardhat-tenderly)
            # that print a banner/warning line to stdout before hardhat's own
            # flatten output -- that banner then lands as the .sol file's first
            # line and breaks solc ("Expected pragma, import directive or
            # contract/interface/... definition"). Hardhat's flatten task always
            # starts its real output with this exact header line, so drop
            # anything before it.
            anchor = "// Sources flattened with hardhat"
            idx = content.find(anchor)
            if idx > 0:
                print(f"  [INFO] stripped {idx} bytes of stdout banner before hardhat flatten header")
                content = content[idx:]
            flat_file.write_text(_downgrade_natspec(_topo_reorder(_dedupe(content))), encoding="utf-8")
            return str(flat_file)
        stderr = result.stderr.decode("utf-8", errors="replace")
        if "HH603" in stderr or "circular" in stderr.lower():
            print(f"  [INFO] hardhat flatten hit cyclic dependency, trying sol-merger")
        else:
            print(f"  [WARN] hardhat flatten returncode={result.returncode}")
    except Exception as e:
        print(f"  [WARN] hardhat flatten exception: {e}")

    # Fallback: sol-merger (handles cyclic dependencies)
    try:
        target_path = web3bugs_project / rel_sol
        if not target_path.exists():
            print(f"  [ERROR] target file not found: {target_path}")
            return None
        result = _run_killable(
            [NPX, "sol-merger", str(target_path), str(WORK_DIR)],
            cwd=None, timeout=180, env=env,
        )
        # sol-merger writes to {outputDir}/{basename}; rename immediately below
        # so a same-basename sibling case can't stomp on it before we read it.
        merged_file = WORK_DIR / Path(rel_sol).name
        if merged_file.exists() and merged_file.stat().st_size > 100:
            content = merged_file.read_text(encoding="utf-8")
            flat_file.write_text(_downgrade_natspec(_topo_reorder(_dedupe(content))), encoding="utf-8")
            if merged_file != flat_file:
                merged_file.unlink()
            print(f"  [OK] sol-merger produced {flat_file.name}")
            return str(flat_file)
        stderr = result.stderr.decode("utf-8", errors="replace")[-300:]
        print(f"  [WARN] sol-merger failed: {stderr}")
    except Exception as e:
        print(f"  [WARN] sol-merger exception: {e}")

    return None


def _invoke_numscout(work: Path, sol_basename: str, contract_name: str,
                     solc_version: str, extra_args=None) -> tuple:
    """Run NumScout once. Returns (result, elapsed, timed_out)."""
    cmd = [str(NUMSCOUT_VENV_PYTHON), str(NUMSCOUT_DIR / "tool.py"),
           "-s", sol_basename, "-cnames", contract_name,
           "-j", "-sv", solc_version, "-glt", str(GLOBAL_TIMEOUT)]
    if extra_args:
        cmd.extend(extra_args)

    # Prepend the NumScout venv's bin/Scripts directory to PATH so the
    # version-pinned solc.exe (mirrored by switch_solc) wins over any
    # other solc on the system PATH.
    venv_bin = NUMSCOUT_DIR / "venv" / ("Scripts" if IS_WINDOWS else "bin")
    sub_env = {**os.environ, "PYTHONUTF8": "1"}
    sub_env["PATH"] = str(venv_bin) + os.pathsep + sub_env.get("PATH", "")

    start = time.time()
    try:
        result = subprocess.run(
            cmd,
            cwd=str(work),
            capture_output=True, timeout=GLOBAL_TIMEOUT + 600,
            env=sub_env,
        )
        return result, time.time() - start, False
    except subprocess.TimeoutExpired:
        return None, time.time() - start, True


def run_numscout(sol_file: str, contract_name: str, solc_version: str, output_file: str,
                  cid: str) -> dict:
    """Run NumScout on a single .sol file. On timeout, retry with tight path limits.

    The work dir is keyed by ``cid``, not ``contract_name`` -- multiple cases can
    target the same contract (e.g. mint vs. burn on ConcentratedLiquidityPool, or
    an annotated case and its not_detectable sibling on the same file), and a
    shared ``run_{contract_name}`` dir let one case's leftover NumScout artifacts
    (bytecode/analysis cache) interfere with a same-contract case run afterward.
    """
    work = WORK_DIR / f"run_{cid}"
    work.mkdir(parents=True, exist_ok=True)

    # Copy sol file to work dir (NumScout needs to run from sol file's directory)
    sol_basename = Path(sol_file).name
    target = work / sol_basename
    shutil.copy2(sol_file, target)
    result_file = work / f"{sol_basename}_{contract_name}.json"

    def _load_and_copy(elapsed, tag=""):
        with open(result_file, encoding="utf-8") as f:
            data = json.load(f)
        data["_elapsed_wall"] = elapsed
        if tag:
            data["_run_tag"] = tag
        # Copy to a temp name first, then atomically rename into place, so a
        # Ctrl-C mid-copy never leaves a partial file that the skip-if-exists
        # resume check would mistake for a completed case.
        tmp_output_file = str(output_file) + ".tmp"
        shutil.copy2(result_file, tmp_output_file)
        os.replace(tmp_output_file, output_file)
        return data

    # Attempt 1: default settings
    # Remove any stale result from previous runs so we can detect fresh output.
    if result_file.exists():
        result_file.unlink()
    result, elapsed, timed_out = _invoke_numscout(work, sol_basename, contract_name, solc_version)
    if result_file.exists():
        return _load_and_copy(elapsed)
    if timed_out:
        print(f"  [WARN] default run timed out ({elapsed:.0f}s), retrying with -ll 2 -dl 100")
    else:
        stderr = result.stderr.decode("utf-8", errors="replace")
        if "encoding/hex: invalid byte" in stderr or "incomplete push instruction" in stderr:
            return {"error": "external_library_linking", "time": elapsed, "stderr": stderr[-500:]}
        if "Solidity compilation failed" in stderr or "compilation failed" in stderr.lower():
            return {"error": "compile_error", "time": elapsed, "stderr": stderr[-500:]}
        if "Targeted contracts weren't found in the source code" in stderr:
            # The target is declared `abstract contract` (confirmed for
            # web3bugs_3_H_04/HourlyBondSubscriptionLending and
            # web3bugs_3_H_05/CrossMarginAccounts) -- crytic-compile never
            # produces bytecode for an abstract contract, so NumScout's
            # bytecode-level symbolic execution structurally cannot see it.
            # Retrying with tighter limits can't fix a missing compiled
            # contract, so fail fast instead of wasting a second run.
            return {"error": "abstract_target", "time": elapsed, "stderr": stderr[-500:]}
        # No result and not a known compile/linking failure — try tight limits too
        print(f"  [WARN] no output ({elapsed:.0f}s), retrying with -ll 2 -dl 100")

    # Attempt 2: tight symbolic-execution limits (loop limit 2, depth limit 100)
    result2, elapsed2, timed_out2 = _invoke_numscout(
        work, sol_basename, contract_name, solc_version,
        extra_args=["-ll", "2", "-dl", "100"],
    )
    if result_file.exists():
        return _load_and_copy(elapsed2, tag="ll2_dl100")
    if timed_out2:
        return {"error": "timeout", "time": elapsed + elapsed2}
    stderr2 = result2.stderr.decode("utf-8", errors="replace")
    return {"error": "no_output", "time": elapsed + elapsed2, "stderr": stderr2[-500:]}


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Run NumScout on RQ3 cases")
    parser.add_argument("--case", help="Run single case by ID")
    parser.add_argument("--source", choices=["numscout", "web3bugs", "all"], default="all")
    parser.add_argument("--run", help="Run name (output subdirectory)", default="run1")
    parser.add_argument("--annotated-only", action="store_true", help="Run only the 48 expressible/annotated cases")
    parser.add_argument("--eligible", action="store_true",
                         help="Run all 74 eligible cases (status in annotated + not_detectable) -- "
                              "independent of IntentChecker's own Expressible/Violated outcome")
    args = parser.parse_args()

    output_dir = SCRIPT_DIR / "outputs" / "numscout" / args.run
    output_dir.mkdir(parents=True, exist_ok=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)

    with open(CASE_MAPPING, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        cases = list(reader)

    if args.case:
        cases = [c for c in cases if c["case_id"] == args.case]
    elif args.annotated_only:
        cases = [c for c in cases if c["status"] == "annotated"]
    elif args.eligible:
        cases = [c for c in cases if c["status"] in ("annotated", "not_detectable")]
    elif args.source != "all":
        cases = [c for c in cases if c["source"] == args.source]

    results_summary = []
    # Defined up front (not just inside the loop) so the final print below
    # doesn't crash with UnboundLocalError when every case is already cached
    # and the loop body never runs.
    summary_file = output_dir / "summary.json"

    # Merge into whatever summary.json already has, keyed by case_id, rather
    # than clobbering it with only this invocation's `cases` subset -- a
    # --case-filtered (or --annotated-only-vs---eligible-narrower) run must
    # not truncate away every other case's already-recorded entry.
    existing_summary = {}
    if summary_file.exists():
        try:
            with open(summary_file, encoding="utf-8") as f:
                existing_summary = {e["case_id"]: e for e in json.load(f)}
        except (json.JSONDecodeError, KeyError):
            existing_summary = {}

    def _write_summary():
        merged = dict(existing_summary)
        for e in results_summary:
            merged[e["case_id"]] = e
        tmp_summary = str(summary_file) + ".tmp"
        with open(tmp_summary, "w", encoding="utf-8") as f:
            json.dump(list(merged.values()), f, indent=2, ensure_ascii=False)
        os.replace(tmp_summary, summary_file)

    def _entry_from_json(cid, json_path, patched=False):
        """Build a summary entry from an existing result JSON."""
        try:
            with open(json_path, encoding="utf-8") as f:
                data = json.load(f)
            defects = [k for k, v in data.get("bool_defect", {}).items() if v]
            status = "ok_patched" if patched else "ok"
            return {
                "case_id": cid, "tool": "numscout",
                "detected": len(defects) > 0,
                "detected_patterns": defects,
                "time": float(data.get("time", 0)),
                "status": status, "outcome": _classify_outcome(status),
                "patched": patched,
            }
        except Exception as e:
            return {"case_id": cid, "tool": "numscout", "detected": False,
                    "detected_patterns": [], "time": 0,
                    "status": f"json_read_error: {e}", "outcome": "failed"}

    for case in cases:
        cid = case["case_id"]
        source = case["source"]
        contract = case["contract_name"]
        solc_ver = case["solc_version"]
        output_file = output_dir / f"{cid}.json"

        patched_file = output_dir / f"{cid}_patched.json"
        if output_file.exists():
            print(f"[SKIP] {cid} - already has result")
            results_summary.append(_entry_from_json(cid, output_file))
            continue
        if patched_file.exists():
            print(f"[SKIP] {cid} - has patched result (external library workaround)")
            results_summary.append(_entry_from_json(cid, patched_file, patched=True))
            continue

        print(f"[RUN] {cid} (contract={contract}, solc={solc_ver})")

        if not switch_solc(solc_ver):
            results_summary.append({"case_id": cid, "tool": "numscout", "detected": False,
                                     "detected_patterns": [], "time": 0,
                                     "status": "solc_missing", "outcome": _classify_outcome("solc_missing")})
            continue

        if source == "numscout":
            sol_file = str(PROJECT_ROOT / case["target_sol_file"])
            if not Path(sol_file).exists():
                print(f"  [ERROR] File not found: {sol_file}")
                results_summary.append({"case_id": cid, "tool": "numscout", "detected": False,
                                         "detected_patterns": [], "time": 0,
                                         "status": "file_not_found", "outcome": _classify_outcome("file_not_found")})
                continue
        else:
            # Web3Bugs: need to flatten
            sol_file = flatten_sol(
                case["contest_number"], case["project_root"],
                case["target_sol_file"], solc_ver, cid
            )
            if not sol_file:
                print(f"  [ERROR] Flatten failed for {cid}")
                results_summary.append({"case_id": cid, "tool": "numscout", "detected": False,
                                         "detected_patterns": [], "time": 0,
                                         "status": "flatten_failed", "outcome": _classify_outcome("flatten_failed")})
                continue

        data = run_numscout(sol_file, contract, solc_ver, str(output_file), cid)

        if "error" in data:
            t = data.get("time", 0)
            print(f"  [ERROR] {data['error']} ({t:.1f}s)")
            status = data["error"]
            entry = {"case_id": cid, "tool": "numscout", "detected": False,
                     "detected_patterns": [], "time": t, "status": status,
                     "outcome": _classify_outcome(status), "stderr": data.get("stderr")}
        else:
            defects = [k for k, v in data.get("bool_defect", {}).items() if v]
            detected = len(defects) > 0
            t = float(data.get("time", 0))
            print(f"  [{'DETECTED' if detected else 'NONE'}] patterns={defects} time={t:.1f}s")
            entry = {"case_id": cid, "tool": "numscout", "detected": detected,
                     "detected_patterns": defects, "time": t, "status": "ok",
                     "outcome": "completed"}

        results_summary.append(entry)

        # Write summary after each case (incremental save, merged with
        # whatever summary.json already had). Atomic (temp + replace) so a
        # Ctrl-C mid-write never corrupts the resume record.
        _write_summary()

    # Unconditional final write covering the complete merged results,
    # including [SKIP]-only entries appended after the last actually-executed
    # case in this invocation -- the loop body above only writes to disk when
    # a case runs fresh (via `continue` on skip), so a run whose tail is all
    # skips would otherwise leave summary.json stuck at whatever it held
    # before this invocation started, even though every case's individual
    # result file is present and correct.
    _write_summary()

    print(f"\nDone. {len(results_summary)} cases processed.")
    print(f"Summary: {summary_file}")


if __name__ == "__main__":
    main()
