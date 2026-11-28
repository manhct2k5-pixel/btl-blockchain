"""Offline VP margin computation. Writes only below ch3_3_3_1/."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from dataclasses import replace
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
WORKSPACE = ROOT.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(WORKSPACE / "baseline"))
from engine import (BINDING_TYPES, InputError, UnknownRule, Proposal, rows, tally,
                    compare_snapshot, select_rule, snapshot_time_valid, level_b_eligibility, number, sha)
from catalog import load_catalog
from integrity import verify_existing, check_provenance
from margins import Problem, all_rays, best_ray, frac, show, changed_totals, evaluate_ray, interval_json
from wallet_solver import solve_subset


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


def write_csv(path, records):
    fields = list(dict.fromkeys(k for row in records for k in row))
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def unique(records, key):
    result = {}
    for row in records:
        if not row.get(key) or row[key] in result:
            raise InputError(f"Empty/duplicate {key}")
        result[row[key]] = row
    return result


def protected_check():
    manifest = json.loads((ROOT / "PROTECTED_INPUTS.json").read_text(encoding="utf-8"))
    for name, digest in manifest.items():
        if not (WORKSPACE / name).is_file() or sha(WORKSPACE / name) != digest:
            raise InputError("Protected input changed: " + name)
    return len(manifest)


def stream_votes(paths, log):
    for path in paths:
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader, 1):
                if None in row or any(v is None for v in row.values()):
                    raise InputError(f"Malformed source CSV {path}:{i}")
                check_provenance(row, log, f"{path.name}:{i}")
                yield row


def target_policy(initial):
    return {"ACCEPTED": "REJECTED", "REJECTED": "ACCEPTED", "FINISHED": "REJECTED"}[initial]


def leaders(values):
    return [i + 1 for i, x in enumerate(values) if x == max(values)]


def attach_witness(row, problem, ray, amount, selected_weights=None, vote_ids=None):
    values = changed_totals(problem, ray.source, ray.destination, amount)
    result = evaluate_ray(problem, ray.source, ray.destination, amount)
    if result.outcome != row["target_outcome"]:
        raise AssertionError("Counterfactual outcome failed independent Baseline check")
    row.update({
        "source_choice_index": "" if ray.source is None else ray.source + 1,
        "source_choice_label": "" if ray.source is None else problem.choices[ray.source],
        "destination_choice_index": ray.destination + 1,
        "destination_choice_label": problem.choices[ray.destination],
        "witness_vp": show(amount),
        "witness_outcome": result.outcome,
        "witness_governance_winner": result.winner,
        "target_verified_by_govern": True,
        "witness_option_vp_json": json.dumps([show(x) for x in values]),
        "witness_vote_count": problem.count + int(ray.source is None and amount > 0),
        "witness_raw_leaders_json": json.dumps(leaders(values)),
        "raw_leader_set_changed": leaders(values) != leaders(problem.totals),
        "vote_vp_total_preserved": sum(values) == sum(problem.totals),
        "selected_wallet_count": "" if selected_weights is None else len(selected_weights),
        "selected_vp_values_json": "" if selected_weights is None else json.dumps([show(x) for x in selected_weights]),
        "witness_vote_id_digest": "" if vote_ids is None else hashlib.sha256("\n".join(sorted(vote_ids)).encode()).hexdigest(),
    })
    if ray.infimum is not None:
        boundary = evaluate_ray(problem, ray.source, ray.destination, ray.infimum)
        row["boundary_outcome"] = boundary.outcome
        row["boundary_winner_equals_threshold"] = (problem.threshold is not None and
                                                    frac(boundary.winner_vp) == problem.threshold)


def ray_details(sid, scenario, rays):
    return [{
        "snapshot_id": sid, "scenario": scenario,
        "source_choice_index": "" if r.source is None else r.source + 1,
        "destination_choice_index": r.destination + 1,
        "target": r.target, "target_intervals_json": json.dumps(interval_json(r.intervals)),
        "infimum_vp": show(r.infimum), "infimum_attained": r.attained,
        "witness_vp": show(r.witness), "witness_outcome": r.witness_outcome,
        "boundary_outcome": r.boundary_outcome
    } for r in rays]


def continuous_row(base, problem, scenario, rays):
    row = dict(base, scenario=scenario, problem_class="ONE_SOURCE_ONE_DESTINATION_CONTINUOUS",
               scenario_feasibility=("UNUSED_SUPPLY_UNOBSERVED" if scenario == "ADD_ELIGIBLE_UNUSED"
                                     else "FRACTIONAL_VP_RELAXATION"),
               is_proven_optimum=False, is_exact_infimum=False, target_verified_by_govern=False)
    ray = best_ray(rays)
    if ray is None:
        row.update(status="INFEASIBLE_IN_DEFINED_RELAXATION", reason="NO_TARGET_INTERVAL",
                   proven_infeasible=True, vp_margin="", lower_bound_vp="", upper_bound_vp="",
                   margin_attained=False, bound_kind="NO_FEASIBLE_POINT")
    else:
        row.update(status="EXACT_MINIMUM" if ray.attained else "INFIMUM_ONLY",
                   reason="", proven_infeasible=False, vp_margin=show(ray.infimum),
                   lower_bound_vp=show(ray.infimum),
                   upper_bound_vp=show(ray.infimum) if ray.attained else show(ray.witness),
                   margin_attained=ray.attained, is_proven_optimum=ray.attained,
                   is_exact_infimum=True,
                   bound_kind="ATTAINED_MINIMUM" if ray.attained else "UNATTAINED_INFIMUM")
        attach_witness(row, problem, ray, ray.witness)
    return row


def wallet_row(base, problem, rays, votes, exact_limit, max_nodes):
    details, solutions = [], []
    by_choice = defaultdict(list)
    for v in sorted(votes, key=lambda v: v.id):
        by_choice[v.choice - 1].append(v)
    for ray in rays:
        pool = by_choice[ray.source]
        weights = [frac(v.vp) for v in pool]
        result = solve_subset(weights, ray.intervals, exact_limit=exact_limit, max_nodes=max_nodes)
        if result.value is not None:
            check = evaluate_ray(problem, ray.source, ray.destination, result.value)
            if check.outcome != base["target_outcome"]:
                raise AssertionError("Whole-wallet witness failed govern")
        solutions.append((ray, result, pool))
        details.append({
            "snapshot_id": base["snapshot_id"], "scenario": "WHOLE_WALLETS_ONE_SOURCE",
            "source_choice_index": ray.source + 1, "destination_choice_index": ray.destination + 1,
            "wallet_pool_size": len(pool), "method": result.method, "search_nodes": result.nodes,
            "solution_vp": show(result.value), "subset_lattice_lower_bound_vp": show(result.lower_bound),
            "direction_optimality_proven": result.proven,
            "target_intervals_json": json.dumps(interval_json(ray.intervals))
        })
    feasible = [s for s in solutions if s[1].value is not None]
    best = min(feasible, key=lambda s: (s[1].value, s[0].source, s[0].destination)) if feasible else None
    effective_lowers = [(r.value if r.proven else r.lower_bound)
                        for _, r, _ in solutions if r.value is not None or not r.proven]
    effective_lowers = [x for x in effective_lowers if x is not None]
    lower = min(effective_lowers) if effective_lowers else None
    proven = all(r.proven or (best is not None and r.lower_bound is not None and r.lower_bound >= best[1].value)
                 for _, r, _ in solutions)
    row = dict(base, scenario="WHOLE_WALLETS_ONE_SOURCE",
               problem_class="INDIVISIBLE_SUBSET_ONE_SOURCE_ONE_DESTINATION",
               scenario_feasibility="EXISTING_VOTES_COUNTERFACTUAL_NOT_CONTROLLED_WALLETS",
               is_proven_optimum=False, is_exact_infimum=False,
               target_verified_by_govern=False, search_nodes=sum(r.nodes for _, r, _ in solutions),
               lower_bound_vp=show(lower), margin_attained=best is not None)
    if best is None:
        row.update(status="INFEASIBLE_IN_DEFINED_WALLET_MODEL" if proven else "SEARCH_LIMIT_NO_WITNESS",
                   reason="ALL_DIRECTIONS_PROVEN_INFEASIBLE" if proven else "DETERMINISTIC_NODE_LIMIT",
                   proven_infeasible=proven, vp_margin="", upper_bound_vp="",
                   bound_kind="NO_FEASIBLE_SUBSET" if proven else "LOWER_BOUND_ONLY")
    else:
        ray, result, pool = best
        row.update(status="EXACT_MINIMUM" if proven else "FEASIBLE_UPPER_BOUND",
                   reason="" if proven else "DETERMINISTIC_NODE_LIMIT",
                   proven_infeasible=False, vp_margin=show(result.value),
                   upper_bound_vp=show(result.value),
                   lower_bound_vp=show(result.value if proven else lower),
                   is_proven_optimum=proven,
                   bound_kind="ATTAINED_MINIMUM" if proven else "FEASIBLE_UPPER_BOUND",
                   wallet_method=result.method)
        selected = [pool[i] for i in result.selected]
        attach_witness(row, problem, ray, result.value,
                       [frac(v.vp) for v in selected], [v.id for v in selected])
        if sum((frac(v.vp) for v in selected), F(0)) != result.value:
            raise AssertionError("Serialized whole-wallet witness inconsistent")
    return row, details


def quantile(values, q):
    values = sorted(values)
    if not values:
        return ""
    position = F(len(values) - 1) * q
    lo = position.numerator // position.denominator
    hi = -((-position.numerator) // position.denominator)
    return show(values[lo] * (hi - position) + values[hi] * (position - lo)) if hi != lo else show(values[lo])


def summarize(result):
    primary = [r for r in result if r["primary_binding_B"]]
    by_scenario = {}
    for scenario in ("TRANSFER_CONTINUOUS", "ADD_ELIGIBLE_UNUSED", "WHOLE_WALLETS_ONE_SOURCE"):
        selected = [r for r in primary if r["scenario"] == scenario]
        by_scenario[scenario] = {
            "proposals": len(selected), "status": dict(Counter(r["status"] for r in selected)),
            "verified_witnesses": sum(r["target_verified_by_govern"] for r in selected),
            "zero_infimum_unattained": sum(r["status"] == "INFIMUM_ONLY" and r["vp_margin"] == "0" for r in selected),
            "proven_attained_optima": sum(r.get("is_proven_optimum", False) for r in selected),
            "quantiles_by_status": {}
        }
        for status in sorted({r["status"] for r in selected}):
            values = [frac(r["vp_margin"]) for r in selected if r["status"] == status and r.get("vp_margin", "") != ""]
            if values:
                by_scenario[scenario]["quantiles_by_status"][status] = {
                    "n": len(values), "min": show(min(values)), "q25": quantile(values, F(1, 4)),
                    "median": quantile(values, F(1, 2)), "q75": quantile(values, F(3, 4)), "max": show(max(values))
                }
    return by_scenario


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--exact-wallet-limit", type=int, default=28)
    parser.add_argument("--wallet-node-limit", type=int, default=10000)
    args = parser.parse_args(argv)
    output = args.output.resolve()
    if not output.is_relative_to(ROOT):
        raise InputError("Output must remain within ch3_3_3_1/")
    if not 0 <= args.exact_wallet_limit <= 32 or args.wallet_node_limit < 0:
        raise InputError("Invalid deterministic search limits")
    output.mkdir(parents=True, exist_ok=True)
    protected = protected_check()
    print("Read-only source integrity and independent tally...", flush=True)
    source = WORKSPACE / "data_enrichment"
    integrity = verify_existing(source)
    log = integrity.pop("source_log")
    metadata = rows(source / "proposal_metadata.csv") + rows(source / "recent/proposal_metadata.csv")
    for r in metadata:
        check_provenance(r, log, r["snapshot_id"])
    proposals = {sid: Proposal.parse(r) for sid, r in unique(metadata, "snapshot_id").items()}
    validation = unique(rows(WORKSPACE / "baseline/BASELINE_VALIDATION.csv"), "snapshot_id")
    if set(proposals) != set(validation):
        raise InputError("Validation/proposal FK coverage differs")
    rules = load_catalog(source)
    supplied = unique(rows(source / "historical_rules.csv"), "snapshot_id")
    catalog_prior = json.loads((WORKSPACE / "baseline/RULE_CATALOG.json").read_text(encoding="utf-8"))
    if {r.commit: r.source_sha256 for r in rules} != {r["commit"]: r["source_sha256"] for r in catalog_prior}:
        raise InputError("Rule catalog hash differs")
    historical = {sid for sid, p in proposals.items() if p.raw["cohort"] == "historical"}
    if set(supplied) != historical:
        raise InputError("Historical rule FK coverage differs")
    archive_file = next((source / "raw_downloads").glob("transparency_archive_proposals_json_*"))
    archive = unique(json.loads(archive_file.read_text(encoding="utf-8")), "snapshot_id")
    issues = defaultdict(set)
    for r in rows(WORKSPACE / "baseline/BASELINE_MISMATCHES.csv"):
        if r["snapshot_id"] not in proposals:
            raise InputError("Mismatch record FK invalid")
        issues[r["snapshot_id"]].add(r["issue_code"])
    tallies = tally(proposals, stream_votes([source / "votes_recovered.csv", source / "recent/votes_recovered.csv"], log))
    results, directions, wallet_directions = [], [], []
    verified_b, verified_binding, verified_matches, input_votes = 0, 0, 0, sum(len(t.votes) for t in tallies.values())
    scenarios = ("TRANSFER_CONTINUOUS", "ADD_ELIGIBLE_UNUSED", "WHOLE_WALLETS_ONE_SOURCE")
    for index, sid in enumerate(sorted(proposals), 1):
        p, votes, old = proposals[sid], tallies[sid], validation[sid]
        candidate = select_rule(rules, p.end, p.raw["cohort"])
        if sid in supplied and supplied[sid]["rule_code_candidate"] != (candidate.commit if candidate else ""):
            raise InputError("Rule candidate differs from historical source")
        g = archive.get(sid)
        threshold = number(g["required_to_pass"], sid) if g and g.get("required_to_pass") is not None else None
        problem, decision = None, None
        if candidate and g:
            problem = Problem(p.choices, tuple(frac(x) for x in votes.totals), len(votes.votes),
                              frac(threshold) if threshold is not None else None, candidate)
            try:
                decision = problem.evaluate()
            except UnknownRule:
                pass
        ref = compare_snapshot(p, votes)
        a_ready = (all(ref[k] for k in ("count_match", "option_match", "total_match")) and
                   all(v.state == "final" for v in votes.votes) and
                   p.raw["snapshot_state"] == "closed" and p.raw["scores_state"] == "final")
        b_ready, reason = level_b_eligibility(p, a_ready, candidate, g, 1682850399, snapshot_time_valid(p))
        if b_ready and decision is None:
            b_ready, reason = False, "RULE_EVALUATION_UNSUPPORTED"
        if b_ready != (old["level_b_eligible_pre_outcome"] == "True") or a_ready != (old["level_a_final"] == "True"):
            raise InputError("Recomputed A/B eligibility differs")
        if decision and decision.outcome != old["computed_governance_outcome"]:
            raise InputError("Independently reconstructed original outcome differs")
        if ([show(frac(x)) for x in votes.totals] != [show(frac(x)) for x in json.loads(old["computed_option_vp_json"])] or
                len(votes.votes) != int(old["computed_votes"])):
            raise InputError("Independent original tally differs from Baseline validation")
        primary = b_ready and p.raw["governance_type"] in BINDING_TYPES
        observed_status = g['status'] if g else p.raw.get('governance_status_current', '')
        expected = {'passed': 'ACCEPTED', 'enacted': 'ACCEPTED',
                    'rejected': 'REJECTED', 'finished': 'FINISHED'}.get(observed_status, '')
        independently_matched = bool(b_ready and expected and decision and decision.outcome == expected)
        if observed_status != old['official_status_observed']:
            raise InputError('Archived official status differs from Baseline')
        if b_ready and str(independently_matched) != old['governance_match']:
            raise InputError('Independent official outcome comparison differs')
        verified_b += b_ready
        verified_binding += primary
        verified_matches += primary and independently_matched
        target = target_policy(decision.outcome) if primary else ""
        base = {
            "snapshot_id": sid, "proposal_type": p.raw["governance_type"], "cohort": p.raw["cohort"],
            "created_utc": p.raw["created_utc"], "voting_end_utc": p.raw["end_utc"], "phase": old["phase"],
            "original_outcome": decision.outcome if decision else "", "target_outcome": target,
            "target_policy": "ACCEPTED_TO_REJECTED_REJECTED_TO_ACCEPTED_FINISHED_TO_REJECTED" if primary else "",
            "candidate_rule_commit": candidate.commit if candidate else "", "candidate_rule_family": candidate.family if candidate else "",
            "threshold_vp": show(frac(threshold)) if threshold is not None else "",
            "original_option_vp_json": json.dumps([show(frac(x)) for x in votes.totals]),
            "original_raw_leaders_json": json.dumps(leaders(tuple(frac(x) for x in votes.totals))),
            "original_votes": len(votes.votes), "original_total_vp": show(frac(votes.total)),
            "original_winner_equals_threshold": bool(decision and threshold is not None and decision.winner_vp == threshold),
            "level_a_final": a_ready, "level_b_eligible_pre_outcome": b_ready,
            "primary_binding_B": primary, "level_c_source_selected": old["level_c_source_selected"] == "True",
            "production_deployment_verified": False, "default_definition_gap": old["default_dependency_gap"] == "True",
            "manual_fields_present_current": old["manual_adjustment_fields_present_current"] == "True",
            "budget_layer_unverified": old["budget_layer_unverified"] == "True",
            "official_status_observed": old["official_status_observed"], "original_governance_match": old["governance_match"],
            "source_issue_codes_json": json.dumps(sorted(issues[sid])),
            "unit": "VP", "money_cost_status": "INSUFFICIENT_ECONOMIC_DATA", "money_cost_usd": "",
            "physical_attack_feasibility_certified": False,
        }
        if not primary:
            for scenario in scenarios:
                results.append(dict(base, scenario=scenario, status="NOT_EVALUATED",
                                    reason=("B_NONBINDING_TARGET_NOT_PREDEFINED" if b_ready else reason),
                                    vp_margin="", bound_kind="NOT_COMPUTED", margin_attained=False,
                                    is_proven_optimum=False, is_exact_infimum=False,
                                    target_verified_by_govern=False, proven_infeasible=False))
            continue
        transfer = all_rays(problem, "TRANSFER_CONTINUOUS", target)
        addition = all_rays(problem, "ADD_ELIGIBLE_UNUSED", target)
        results.append(continuous_row(base, problem, "TRANSFER_CONTINUOUS", transfer))
        results.append(continuous_row(base, problem, "ADD_ELIGIBLE_UNUSED", addition))
        directions.extend(ray_details(sid, "TRANSFER_CONTINUOUS", transfer))
        directions.extend(ray_details(sid, "ADD_ELIGIBLE_UNUSED", addition))
        row, detail = wallet_row(base, problem, transfer, votes.votes, args.exact_wallet_limit, args.wallet_node_limit)
        results.append(row)
        wallet_directions.extend(detail)
        if verified_binding % 100 == 0:
            print(f"Analyzed {verified_binding} binding B proposals...", flush=True)
    if (len(proposals), input_votes, verified_b, verified_binding, verified_matches) != (2852, 177729, 1667, 1023, 1016):
        raise InputError("Population differs from independently verified source scope")
    write_csv(output / "CH3_3_3_1_VP_MARGIN_RESULTS.csv", results)
    write_csv(output / "DIRECTION_INTERVALS.csv", directions)
    write_csv(output / "WALLET_DIRECTION_CERTIFICATES.csv", wallet_directions)
    metrics = []
    for group in ("proposal_type", "phase", "candidate_rule_family"):
        for value in sorted({r[group] for r in results if r["primary_binding_B"]}):
            selected = [r for r in results if r["primary_binding_B"] and r[group] == value]
            for scenario, metric in summarize(selected).items():
                metrics.append({"group": group, "value": value, "scenario": scenario,
                                "proposals": metric["proposals"], "status_counts_json": json.dumps(metric["status"]),
                                "quantiles_by_status_json": json.dumps(metric["quantiles_by_status"])})
    write_csv(output / "GROUP_METRICS.csv", metrics)
    summary = {
        "source_proposals": len(proposals), "source_votes": input_votes, "B": verified_b,
        "binding_B": verified_binding, "binding_B_matching_official": verified_matches,
        "binding_B_mismatching_official": verified_binding - verified_matches,
        "binding_B_in_C": sum(r["primary_binding_B"] and r["level_c_source_selected"] for r in results) // 3,
        "binding_B_default_gap": sum(r["primary_binding_B"] and r["default_definition_gap"] for r in results) // 3,
        "binding_B_budget_flag": sum(r["primary_binding_B"] and r["budget_layer_unverified"] for r in results) // 3,
        "primary_original_outcomes": dict(Counter(r["original_outcome"] for r in results if r["primary_binding_B"] and r["scenario"] == "TRANSFER_CONTINUOUS")),
        "excluded_proposals": len(proposals) - verified_binding,
        "exclusion_reasons": dict(Counter(r["reason"] for r in results if not r["primary_binding_B"] and r["scenario"] == "TRANSFER_CONTINUOUS")),
        "result_rows": len(results), "scenario_results": summarize(results),
        "usd_costs_computed": 0, "search_configuration": vars(args) | {"output": str(output.relative_to(ROOT))},
        "source_integrity": integrity, "protected_source_files_unchanged": protected_check(),
        "network_used": False, "ABM_or_Monte_Carlo_executed": False,
    }
    dump(output / "SUMMARY.json", summary)
    dump(output / "OUTPUT_MANIFEST.json", {p.name: sha(p) for p in output.glob("*.csv")})
    print(json.dumps({k: v for k, v in summary.items() if k not in {"scenario_results", "exclusion_reasons"}}, indent=2, default=str))
    print(json.dumps(summary["scenario_results"], indent=2))
    return summary


if __name__ == "__main__":
    try:
        main()
    except (InputError, UnknownRule, OSError, ValueError, KeyError) as exc:
        print("VP MARGIN ERROR:", exc, file=sys.stderr)
        sys.exit(2)
