import copy
import json
import sys
import tempfile
import unittest
from dataclasses import replace
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from abm_inputs import distribution, phase, quantile, strict_history, training_vote_sample
from engine import (InputError, Proposal, Rule, Tally, UnknownRule, Vote, compare_snapshot, govern,
                    integer, js_keys, level_b_eligibility, number, rows, select_rule, snapshot_time_valid, tally)
from run_baseline import main, official_outcome, summarize, unique_map


def rule(family='invalid_scores', timestamp=150):
    return Rule('fixture_'+family, timestamp, family, 'fixture.ts', 'fixture_sha', 'offline_fixture')


def proposal(choices=('yes', 'no'), strategies=None):
    strategies = strategies or [{'name': 'erc20-balance-of'}, {'name': 'delegation'}]
    raw = {'snapshot_id': 'p', 'choices_json': json.dumps(choices), 'strategies_json': json.dumps(strategies),
           'created': '100', 'start': '100', 'end': '200', 'snapshot_block': '10',
           'snapshot_block_timestamp': '90', 'cohort': 'historical', 'snapshot_votes': '1',
           'scores_json': '[100,0]', 'scores_total': '100',
           'governance_metadata_basis': 'archive_2023_04_30'}
    return Proposal.parse(raw)


def vote(ident='v1', wallet='0x'+'1'*40, created=150, choice=1, vp='100', parts='[40,60]'):
    return {'vote_id': ident, 'snapshot_id': 'p', 'voter': wallet, 'created': str(created),
            'choice_json': json.dumps(choice), 'choice_index': str(choice), 'choice_label': ['yes', 'no'][choice-1] if type(choice) is int and 1 <= choice <= 2 else 'bad',
            'vp': vp, 'vp_by_strategy_json': parts, 'vp_state': 'final', 'source_raw_file': 'fixture.json'}


class InputTests(unittest.TestCase):
    def test_duplicate_proposal_rejected(self):
        with self.assertRaises(InputError):
            unique_map([{'id': 'a'}, {'id': 'a'}], 'id', 'proposals')

    def test_missing_vote_foreign_key_rejected(self):
        r = vote(); r['snapshot_id'] = 'unknown'
        with self.assertRaises(InputError):
            tally({'p': proposal()}, [r])

    def test_duplicate_vote_id_rejected(self):
        with self.assertRaises(InputError):
            tally({'p': proposal()}, [vote(), vote(wallet='0x'+'2'*40)])

    def test_same_wallet_second_version_is_not_automatically_added(self):
        with self.assertRaises(InputError):
            tally({'p': proposal()}, [vote(), vote('v2', created=160, choice=2)])

    def test_wallet_normalization_rejects_case_variants(self):
        r = vote(wallet='0x'+'a'*40)
        s = dict(r, vote_id='v2', voter='0x'+'A'*40)
        with self.assertRaises(InputError):
            tally({'p': proposal()}, [r, s])

    def test_nan_infinite_negative_rejected(self):
        for x in ['NaN', 'Infinity', '-1', '', 'not-a-number']:
            with self.subTest(x=x), self.assertRaises(InputError):
                number(x)

    def test_nonintegral_choice_and_boolean_rejected(self):
        for x in [True, 1.5, 0, 3]:
            with self.subTest(x=x), self.assertRaises(InputError):
                Vote.parse(vote(choice=x), proposal())

    def test_label_is_checked_per_proposal(self):
        p = proposal(('no', 'yes')); r = vote(choice=1)
        with self.assertRaises(InputError):
            Vote.parse(r, p)
        r['choice_label'] = 'no'
        self.assertEqual(tally({'p': p}, [r])['p'].totals, [D(100), D(0)])

    def test_literal_na_is_a_choice_not_null(self):
        p = proposal(('yes', 'N/A')); r = vote(choice=2); r['choice_label'] = 'N/A'
        self.assertEqual(Vote.parse(r, p).choice, 2)

    def test_component_count_and_total_checked(self):
        for parts in ['[100]', '[40,70]']:
            with self.subTest(parts=parts), self.assertRaises(InputError):
                Vote.parse(vote(parts=parts), proposal())

    def test_delegated_power_is_already_in_total(self):
        result = tally({'p': proposal()}, [vote()])['p']
        self.assertEqual(result.total, D(100))
        self.assertEqual(result.votes[0].components[1], D(60))

    def test_decimal_addition_avoids_binary_rounding_in_tally(self):
        result = tally({'p': proposal()}, [
            vote(vp='0.1', parts='[0.1,0]'),
            vote('v2', wallet='0x'+'2'*40, vp='0.2', parts='[0.2,0]')])['p']
        self.assertEqual(result.total, D('0.3'))

    def test_zero_vp_is_not_deleted(self):
        self.assertEqual(len(tally({'p': proposal()}, [vote(vp='0', parts='[0,0]')])['p'].votes), 1)

    def test_voting_window_and_boundaries(self):
        for t in [99, 201]:
            with self.subTest(t=t), self.assertRaises(InputError):
                Vote.parse(vote(created=t), proposal())
        for t in [100, 200]:
            self.assertEqual(Vote.parse(vote(created=t), proposal()).created, t)

    def test_snapshot_future_and_missing_block_time(self):
        p = proposal()
        self.assertTrue(snapshot_time_valid(p))
        self.assertFalse(snapshot_time_valid(replace(p, block_timestamp=103)))
        self.assertFalse(snapshot_time_valid(replace(p, block_timestamp=None)))

    def test_csv_header_and_read_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'bad.csv'; p.write_text('a,a\n1,2\n')
            with self.assertRaises(InputError):
                rows(p)
        with self.assertRaises(InputError):
            rows(Path('nonexistent_fixture.csv'))

    def test_cli_refuses_output_outside_baseline(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(InputError):
            main(['--output', tmp])


class RuleTests(unittest.TestCase):
    def decide(self, labels, values, family='invalid_scores', threshold='0'):
        return govern(tuple(labels), [D(str(v)) for v in values], len(values), D(threshold), rule(family))

    def test_threshold_is_winning_option_not_total_participating(self):
        self.assertEqual(self.decide(['yes', 'no'], [60, 50], threshold='100').outcome, 'REJECTED')

    def test_threshold_equality_is_allowed_but_majority_is_strict(self):
        self.assertEqual(self.decide(['yes', 'no'], [100, 99], threshold='100').outcome, 'ACCEPTED')
        self.assertEqual(self.decide(['yes', 'no'], [100, 100], threshold='100').outcome, 'REJECTED')
        self.assertEqual(self.decide(['yes', 'no'], [99, 98], threshold='100').outcome, 'REJECTED')

    def test_zero_and_empty_threshold_rule_reject(self):
        self.assertEqual(self.decide(['yes', 'no'], [0, 0]).outcome, 'REJECTED')
        self.assertEqual(self.decide(['A', 'B'], [0, 0]).outcome, 'REJECTED')

    def test_threshold_absent_is_not_silently_assumed(self):
        with self.assertRaises(UnknownRule):
            govern(('yes', 'no'), [D(2), D(1)], 2, None, rule())

    def test_unreviewed_family_is_an_unknown_rule(self):
        with self.assertRaises(UnknownRule):
            self.decide(['yes', 'no'], [10, 1], 'not_reviewed')

    def test_early_numeric_key_source_bug_is_not_silently_repaired(self):
        self.assertEqual(self.decide(['yes', 'no'], [10, 1], 'early_index_bug').outcome, 'REJECTED')
        empty = govern(('yes', 'no'), [D(0), D(0)], 0, D(0), rule('early_index_bug_empty'))
        self.assertEqual(empty.outcome, 'FINISHED')

    def test_no_rule_is_not_defaulted_to_current_version(self):
        with self.assertRaises(UnknownRule):
            govern(('yes', 'no'), [D(2), D(1)], 2, D(0), None)
        self.assertIsNone(select_rule([rule()], 1700000000, 'recent'))

    def test_version_uses_close_not_future_commit(self):
        a, b = rule('threshold', 100), rule('invalid_scores', 200)
        self.assertEqual(select_rule([a, b], 150, 'historical'), a)
        self.assertIsNone(select_rule([a, b], 99, 'historical'))
        g = {'required_to_pass': 0, 'configuration': {'choices': ['yes', 'no']}}
        self.assertEqual(level_b_eligibility(proposal(), True, rule(timestamp=201), g, 1000, True),
                         (False, 'FUTURE_RULE_VERSION'))

    def test_missing_reference_does_not_shrink_primary_B_denominator(self):
        base = {'computed_votes': 1, 'snapshot_total_match': True, 'snapshot_option_match': True,
                'snapshot_count_match': True, 'level_a_final': True,
                'level_b_eligible_pre_outcome': True, 'governance_comparison_available': True,
                'governance_match': True, 'default_dependency_gap': False, 'level_c_source_selected': False}
        missing = dict(base, governance_comparison_available=False, governance_match='')
        report = summarize([base, missing])
        self.assertEqual(report['level_b_match_rate'], .5)
        self.assertEqual(report['level_b_reference_coverage'], .5)
        self.assertEqual(report['level_b_match_rate_among_comparable'], 1)

    def test_invalid_winner_rejects_custom_poll(self):
        d = self.decide(['option A', 'option B', 'Invalid question/options'], [10, 9, 11])
        self.assertEqual(d.outcome, 'REJECTED')

    def test_invalid_winner_was_not_a_rule_before_added(self):
        self.assertEqual(self.decide(['A', 'Invalid question/options'], [1, 10], 'threshold').outcome, 'FINISHED')

    def test_arbitrary_poll_is_finished_above_threshold(self):
        self.assertEqual(self.decide(['A', 'B', 'Invalid question/options'], [10, 1, 0], threshold='10').outcome, 'FINISHED')

    def test_accept_reject_and_for_against_have_versioned_option_sets(self):
        for yes, no in [('accept', 'reject'), ('for', 'against')]:
            self.assertEqual(self.decide([yes, no, 'Invalid question/options'], [10, 1, 0]).outcome, 'ACCEPTED')
            self.assertEqual(self.decide([yes, no], [10, 1]).outcome, 'FINISHED')
            self.assertEqual(self.decide([yes, no], [10, 1], 'early_three').outcome, 'ACCEPTED')

    def test_abstain_not_winner_and_not_added_to_yes(self):
        d = self.decide(['yes', 'no', 'abstain'], [10, 9, 1000], 'abstain_legacy', threshold='11')
        self.assertEqual(d.outcome, 'REJECTED')
        d = self.decide(['yes', 'no', 'abstain'], [10, 9, 1000], 'abstain_legacy')
        self.assertEqual(d.outcome, 'ACCEPTED')
        self.assertTrue(d.default_dependency_gap)

    def test_march_17_legacy_yes_no_gap_and_march_24_fix(self):
        self.assertEqual(self.decide(['yes', 'no'], [10, 1], 'abstain_default').outcome, 'FINISHED')
        self.assertEqual(self.decide(['yes', 'no'], [10, 1], 'abstain_legacy').outcome, 'ACCEPTED')

    def test_tie_winner_first_then_last_is_source_semantics(self):
        labels = ['A', 'Invalid question/options']
        self.assertEqual(self.decide(labels, [10, 10], 'invalid_scores').outcome, 'FINISHED')
        self.assertEqual(self.decide(labels, [10, 10], 'abstain_legacy').outcome, 'REJECTED')

    def test_duplicate_labels_follow_each_source_projection(self):
        labels = ['A', 'A', 'Invalid question/options']
        old = self.decide(labels, [6, 6, 10], 'invalid_votes')
        new = self.decide(labels, [6, 6, 10], 'invalid_scores')
        self.assertEqual(old.outcome, 'FINISHED')
        self.assertEqual(new.outcome, 'REJECTED')

    def test_javascript_numeric_key_order(self):
        self.assertEqual(js_keys({'2': D(1), '1': D(1), '01': D(1), 'A': D(1)}), ['1', '2', '01', 'A'])

    def test_unknown_prototype_like_label_is_not_executed(self):
        with self.assertRaises(UnknownRule):
            self.decide(['__proto__', 'yes'], [1, 2])

    def test_no_strip_normalization_is_invented(self):
        self.assertEqual(self.decide(['yes ', 'no'], [10, 1]).outcome, 'FINISHED')

    def test_published_scores_poisoning_does_not_change_vote_totals_or_outcome(self):
        p = proposal(); result = tally({'p': p}, [vote()])['p']
        before = govern(p.choices, result.totals, 1, D(0), rule()).outcome
        p.raw['scores_json'] = '[0,999999]'; p.raw['scores_total'] = '999999'
        self.assertFalse(compare_snapshot(p, result)['option_match'])
        self.assertEqual(govern(p.choices, result.totals, 1, D(0), rule()).outcome, before)

    def test_official_labels_cannot_change_B_gate_or_formula(self):
        p = proposal(); g = {'required_to_pass': 0, 'configuration': {'choices': ['yes', 'no']}, 'status': 'passed'}
        gate = level_b_eligibility(p, True, rule(), g, 1000, True)
        g['status'] = 'rejected'; g['passed_by'] = 'committee'
        self.assertEqual(level_b_eligibility(p, True, rule(), g, 1000, True), gate)
        self.assertTrue(gate[0])
        self.assertNotEqual(official_outcome('passed'), official_outcome('rejected'))

    def test_budget_and_manual_layers_do_not_fix_tally_outcome(self):
        p = proposal(); g = {'required_to_pass': 0, 'configuration': {'choices': ['yes', 'no']}, 'type': 'grant',
                             'budget_available': 0, 'passed_by': 'committee'}
        self.assertTrue(level_b_eligibility(p, True, rule(), g, 1000, True)[0])
        self.assertEqual(self.decide(['yes', 'no'], [10, 1]).outcome, 'ACCEPTED')

    def test_types_do_not_imply_an_unobserved_threshold(self):
        p = proposal()
        for kind in ['grant', 'poi', 'ban_name', 'linked_wearables', 'governance', 'catalyst', 'poll', 'draft']:
            g = {'type': kind, 'required_to_pass': 20, 'configuration': {'choices': ['yes', 'no']}}
            with self.subTest(kind=kind):
                self.assertTrue(level_b_eligibility(p, True, rule(), g, 1000, True)[0])
                self.assertEqual(self.decide(['yes', 'no'], [10, 1], threshold=str(g['required_to_pass'])).outcome, 'REJECTED')


class TemporalTests(unittest.TestCase):
    def test_holdout_values_cannot_change_development_sample(self):
        p = proposal()
        training = Vote.parse(vote(), p)
        held = Vote.parse(vote('hold', wallet='0x'+'2'*40, vp='999999', parts='[999999,0]'), p)
        tables = {'train': Tally([D(100), D(0)], [training]), 'hold': Tally([D(999999), D(0)], [held])}
        flags = {'train': {'level_b_eligible_pre_outcome': True, 'phase': 'development'},
                 'hold': {'level_b_eligible_pre_outcome': True, 'phase': 'final_historical'}}
        ids, selected = training_vote_sample(tables, flags)
        self.assertEqual(ids, {'train'})
        self.assertEqual([v.vp for v in selected], [D(100)])

    def test_phase_boundaries(self):
        self.assertEqual(phase(1640995199, 'historical'), 'development')
        self.assertEqual(phase(1640995200, 'historical'), 'validation')
        self.assertEqual(phase(1672531200, 'historical'), 'final_historical')
        self.assertEqual(phase(1672531200, 'recent'), 'recent_tally_only')

    def test_history_excludes_equal_timestamp_and_future(self):
        p = proposal()
        data = [Vote.parse(vote('v1', created=120), p), Vote.parse(vote('v2', created=120), p),
                Vote.parse(vote('v3', created=130), p)]
        self.assertEqual(strict_history(data), {'v1': 0, 'v2': 0, 'v3': 2})
        later = Vote.parse(vote('v4', created=190), p)
        self.assertEqual({k: v for k, v in strict_history(data+[later]).items() if k != 'v4'}, strict_history(data))

    def test_participant_statistics_have_no_eligible_turnout(self):
        self.assertAlmostEqual(distribution([D(1), D(1)])['gini_participants'], 0)
        self.assertAlmostEqual(distribution([D(0), D(2)])['gini_participants'], .5)
        self.assertIsNone(distribution([])['gini_participants'])
        self.assertIsNone(quantile([], .5))


if __name__ == '__main__':
    unittest.main()
