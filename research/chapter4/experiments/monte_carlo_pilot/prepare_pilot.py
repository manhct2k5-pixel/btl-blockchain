"""Freeze finite Level-A design and prior artifacts before first pilot execution."""
import json,hashlib,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
WS=ROOT.parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
def main():
    if (ROOT/'PROTECTED_INPUTS.json').exists():raise RuntimeError('Pilot design already frozen')
    prior={};read={}
    for p in sorted(WS.rglob('*')):
        if not p.is_file() or ROOT in p.parents or any(x in p.parts for x in ('.git','.venv','__pycache__')):continue
        n=p.relative_to(WS).as_posix();prior[n]=sha(p)
        if p.suffix in ('.md','.py','.json') and p.stat().st_size<1000000:
            read[n]={'characters_read':len(p.read_text(encoding='utf-8-sig')),'sha256':prior[n]}
    dump(ROOT/'PROTECTED_INPUTS.json',prior);dump(ROOT/'READING_INDEX.json',read)
    distributions={}
    def dist(n,kind,unit,params,reason,dependency='Independent stream draws unless explicitly conditioned below'):
        distributions[n]=dict(kind=kind,unit=unit,parameters=params,reason=reason,dependency=dependency,
            evidence='SYNTHETIC_ASSUMPTION')
    dist('family_main','choice','category',dict(values=['SWITCH','BRIBE_E','MOBILIZE','SPLIT']),'Exercise four supported action paths')
    dist('family_ve','choice','category',dict(values=['SWITCH','BRIBE_E','MOBILIZE']),'SPLIT of locked assets remains unsupported')
    dist('source_vp','randint','VP',dict(low=10000,high=300000),'Finite registry spanning the fixed cap')
    dist('mana_balance','randint','MANA',dict(low=10,high=100),'Independent asset-first VE cohort')
    dist('governance_value','randint','individual_chi',dict(low=-6,high=6),'Heterogeneous positive/negative state values')
    for n,unit,values,reason in [
        ('attacker_benefit','individual_chi',[0,5,10,20,40],'Include low incentives and profitable hypothetical attempts'),
        ('epsilon','individual_chi',[0,1,2],'Strict decision thresholds and weak-boundary refusal'),
        ('attacker_budget','TEST_COIN',[0,2,4,8,16,32],'Finite insufficient/sufficient peak funding'),
        ('other_budget','TEST_COIN',[0,1,3,8],'Recipient fee constraints'),
        ('offer','TEST_COIN',[1,3,6],'Finite nonoptimized offers'),
        ('setup_fee','TEST_COIN',[0,1],'Allow failed attempts with sunk fees'),
        ('action_fee','TEST_COIN',[0,1],'Do not finance current fees from future bribes'),
        ('resource_cost','individual_chi',[0,1],'Explicit reversible-test cost inputs'),
        ('risk_cost','individual_chi',[0,1],'Declared state-independent disutility'),
        ('opportunity_cost','individual_chi',[0,1],'Separate utility cost of liquidity commitment'),
        ('capital_cost','individual_chi',[0,1],'Separate declared financing disutility'),
        ('attacker_belief_keep','probability',['0','0.25','0.5'],'Ex ante subjective baseline belief'),
        ('attacker_belief_act','probability',['0.5','0.75','1'],'Subjective action belief, not final outcome'),
        ('voter_belief_keep','probability',['0','0.5','1'],'Independent action-specific response beliefs'),
        ('voter_belief_act','probability',['0','0.5','1'],'No imposed acceptance probability'),
        ('expected_payment_fraction','fraction',['0','0.5','1'],'Attacker expectation only; full liability still funded'),
        ('lock_amount_fraction','fraction',['0.5','1'],'Finite fraction of declared MANA'),
        ('lock_remaining_fraction','fraction',['0.25','0.5','1'],'Different durations before scoring'),
        ('decision_delay','seconds',[1,2,3],'Strictly later recipient/decision context')]:
        dist(n,'choice',unit,dict(values=values),reason)
    for n,p in [('initial_yes','0.5'),('rights_granted','0.9'),('replace_allowed','0.9'),
                ('late_action','0.05'),('shared_controller','0.25'),('future_lock_extension','0.25')]:
        dist(n,'bernoulli','boolean',dict(probability=p),'Exercise declared structural cases without outcome filtering')
    contract=dict(schema='4.3-pilot-level-a-v1',level='A_SYNTHETIC_ASSUMPTION',model_version='ATTACK_MODEL_PILOT_V2',
        master_seed=4302026,main_worlds=100,ve_worlds=20,base_voters=4,split_aliases=3,
        mechanisms_main=['TW','QV','CAP'],mechanisms_ve=['VE'],
        cap_vp='100000',qv_formula_variant='WALLET_SQRT_SINGLE_CHOICE_V1',
        qv_numeric_patch='QV_NUMERIC_TYPED_CACHE_V2',
        outcome_policy='HYPOTHETICAL_COMMON_BINARY_STRICT_MAJORITY_NO_QUORUM_V1',
        target_outcome='ACCEPTED',target_choice=1,
        proposal=dict(epoch=1700000000,created_offset=10,start_offset=20,end_offset=100,network='1',block=42),
        ve=dict(asset='MANA',network='1',max_seconds=31536000,min_seconds=86400,reference_vp_per_mana='1',ve_points_per_mana='1'),
        money_to_utility='1',distributions=distributions,
        dependency_rules=[
            'One shared principal budget per controller; receiver wallet 2 may share wallet 1 controller',
            'Denied rights imply no baseline ballot; MOBILIZE fixes target wallet baseline to None',
            'SPLIT source is attacker-controlled, GRANTED and baseline Yes; aliases zero until allocation',
            'SPLIT conserves source across four equal allocations before snapshot',
            'Target outcome and choice fixed globally, never conditioned on computed outcome',
            'VE balances drawn as MANA first; reference VP only declared 1 VP/MANA',
            'Future lock extensions never alter frozen rights',
            'No rejection sampling by attack feasibility, result or favorable outcome'],
        time_contract=dict(time_to_decision='Declared decision context minus publication for attempted procedure',
            SWITCH='OWN_CONTROLLED_BALLOT_ACTION',MOBILIZE='SIMULTANEOUS_RESPONSE_ATOMIC_BATCH',
            SPLIT='PRE_SNAPSHOT_FIXED_SOURCE_PARTITION',BRIBE_E='VERIFY_FINAL_ACTION_PAY_AND_REFUND',
            no_attempt='All action durations null; no fabricated completed action',
            no_blockchain_latency_claim=True),
        paired_unit='One generated world; mechanism absent from seed/input-generation streams',
        statistical_scope='Conditional on locked synthetic distributions; independent world is sampling unit',
        intervals=dict(method='Wilson 95% per known attempted and eligible-known policy yield',z=1.959963984540054,
            paired='Descriptive matched differences and discordant counts; no independent-sample CI'),
        calibrated=False,large_scale_enabled=False,sensitivity_analysis=False,actual_blockchain_transactions=False)
    dump(ROOT/'MC_EXPERIMENT_CONTRACT.json',contract)
    dump(ROOT/'DESIGN_FREEZE.json',dict(contract_sha256=sha(ROOT/'MC_EXPERIMENT_CONTRACT.json'),
        frozen_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        frozen_before_first_pilot=True,prior_files=len(prior)))
    print(json.dumps({'prior_files':len(prior),'text_files_read':len(read),'contract_sha256':sha(ROOT/'MC_EXPERIMENT_CONTRACT.json')}))
if __name__=='__main__':main()
