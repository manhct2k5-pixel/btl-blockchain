// Execute cached historical voting functions with in-memory I/O stubs; never network.
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import crypto from 'node:crypto';
import { stripTypeScriptTypes } from 'node:module';
import { fileURLToPath } from 'node:url';

const args = Object.fromEntries(process.argv.slice(2).reduce((all, arg, i, list) => {
  if (arg.startsWith('--')) all.push([arg.slice(2), list[i+1]]);
  return all;
}, []));
const sourceRoot = path.resolve(args.source || 'data_enrichment');
const output = path.resolve(args.output || 'baseline/SOURCE_PARITY.json');
const baselineRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)));
if (!output.startsWith(baselineRoot+path.sep)) throw new Error('Output must be below baseline/');
const catalog = JSON.parse(fs.readFileSync(args.catalog || 'baseline/RULE_CATALOG.json', 'utf8'));
const cases = JSON.parse(fs.readFileSync(args.cases || 'baseline/ORACLE_CASES.json', 'utf8'));

function load(relative, digest) {
  const file = path.resolve(sourceRoot, relative);
  if (!file.startsWith(sourceRoot+path.sep)) throw new Error('Unsafe source path');
  const content = fs.readFileSync(file, 'utf8');
  if (digest && crypto.createHash('sha256').update(content).digest('hex') !== digest)
    throw new Error('Historical source checksum changed');
  // Remove imports, then erase/transform TS with Node's parser, not regex type erasure.
  const isolated = content.replace(/^import[\s\S]*?\bfrom\s*['"][^'"]+['"];?[ \t]*\r?$/gm, '');
  return stripTypeScriptTypes(isolated, { mode: 'transform' }).replace(/\bexport\s+/g, '');
}

const contexts = new Map();
for (const rule of catalog) {
  const state = { active: null, captured: null };
  const voteMap = () => Object.fromEntries(state.active.votes.map(v => [v.voter, v]));
  const context = vm.createContext({
    ProposalModel: {
      getFinishedProposal: async () => [state.active.proposal],
      getFinishedProposals: async () => [state.active.proposal],
      finishProposal: async (ids, status) => { state.captured = status; },
      activateProposals: async () => 0
    },
    VotesModel: { getVotes: async () => ({ votes: voteMap() }) },
    getSnapshotProposalVotes: async () => voteMap(),
    updateSnapshotProposalVotes: async () => voteMap(),
    SnapshotGraphql: { get: () => ({ getProposalScores: async () => state.active.totals }) },
    UpdateModel: { createPendingUpdates: async () => {} },
    DiscordService: { finishProposal: async () => {} },
    commentProposalUpdateInDiscourse: async () => {},
    ProposalStatus: { Rejected: 'rejected', Passed: 'passed', Finished: 'finished' },
    ProposalType: { Grant: 'grant' },
    INVALID_PROPOSAL_POLL_OPTIONS: 'Invalid question/options',
    // Explicit inherited candidate. Its definition was not in the offline source archive.
    DEFAULT_CHOICES: ['yes', 'no', 'abstain'],
    config: { getEnv: () => 'local' }, Env: { LOCAL: 'local', DEVELOPMENT: 'development' },
    console: { log: () => {} }
  }, { codeGeneration: { strings: false, wasm: false } });
  const helper = rule.helper_path ? load(rule.helper_path, rule.helper_sha256) : '';
  vm.runInContext(helper+'\n'+load(rule.source_path, rule.source_sha256), context, { timeout: 5000 });
  contexts.set(rule.commit, { state, context, rule });
}
const results = [];
for (const item of cases) {
  const entry = contexts.get(item.commit);
  if (!entry) throw new Error('Unknown oracle rule commit: '+item.commit);
  const { state, context } = entry;
  state.active = {
    ...item,
    proposal: { id: item.id, snapshot_id: item.id, type: 'baseline',
      required_to_pass: item.threshold, configuration: { choices: item.choices } }
  };
  state.captured = null;
  context.activeProposal = state.active.proposal;
  context.activeContext = { log: () => {}, error: (...items) => { throw new Error(items.join(' ')); } };
  let result;
  if (vm.runInContext('typeof calculateOutcome', context) === 'function') {
    result = await vm.runInContext('calculateOutcome(activeProposal, activeContext)', context, { timeout: 5000 });
    if (result && typeof result === 'object') result = result.outcomeStatus;
  } else {
    await vm.runInContext('finishProposal(activeContext)', context, { timeout: 5000 });
    result = ({ passed: 'ACCEPTED', rejected: 'REJECTED', finished: 'FINISHED' })[state.captured];
  }
  results.push({ snapshot_id: item.id, commit: item.commit, python_outcome: item.python_outcome,
    original_source_outcome: result ?? null, matches: result === item.python_outcome,
    default_definition_assumed: entry.rule.default_candidate !== null });
}
const record = { node_version: process.version, network_used: false, cases: results.length,
  matched: results.filter(r => r.matches).length,
  mismatches: results.filter(r => !r.matches),
  default_definition_gap_not_resolved_by_parity: true, results };
fs.writeFileSync(output, JSON.stringify(record, null, 2), 'utf8');
console.log(JSON.stringify({ cases: record.cases, matched: record.matched, mismatches: record.mismatches.length }));
if (record.mismatches.length) process.exitCode = 1;
