import sys,unittest
from pathlib import Path
from decimal import Decimal as D,localcontext
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from qv_numeric_v2 import *
from policies import CommonBox,CappingWeightPolicy,TokenWeighted
from scenario_fixtures import synthetic_proposal,G,A,B,build_ve_case,ve_specs
from policies import VoteEscrowWeightPolicy,InputError,Ballot

class NumericPatchTests(unittest.TestCase):
    def test_validation_before_cached_lookup_all_orders(self):
        for _ in range(20):
            for v in ('1','0','731','0.25','1000000'):
                safe_root(D(v))
                for wrong in (float(v),int(D(v)),v,True,None):
                    with self.assertRaises(InputError):safe_root(wrong)
    def test_nonfinite_negative(self):
        for v in ('-1','NaN','Infinity','-Infinity'):
            with self.assertRaises(InputError):safe_root(D(v))
    def test_formula_no_change_fifty_oracles(self):
        for i in range(50):
            with localcontext() as c:
                c.prec=100
                self.assertEqual(safe_root(D(i)/D(7)),(D(i)/D(7)).sqrt())
    def test_zero_one_decimal(self):
        self.assertEqual([safe_root(D(x)) for x in ('0','1','.04')],[D(0),D(1),D('.2')])
    def test_real_imports(self):
        import engine,mechanism,qv_mechanism,policies
        for m,p in [(engine,WS/'baseline/engine.py'),(mechanism,WS/'chapter4/mechanisms/token_weighted/mechanism.py'),
                    (qv_mechanism,WS/'chapter4/mechanisms/quadratic_voting/qv_mechanism.py'),
                    (policies,WS/'chapter4/mechanisms/vote_escrow_capping/policies.py')]:
            self.assertEqual(Path(m.__file__).resolve(),p.resolve())
    def test_cap_no_redistribution(self):
        p,r=synthetic_proposal('GATE',G)
        b=CommonBox(p,r,'SCENARIO_ASSUMED',CappingWeightPolicy(D(30)),allow_assumed_rights=True)
        votes=[Ballot(p.id,w,k,D(v),(D(v),),p.start+1,str(k),'1',42,'SCENARIO_ASSUMED','SCENARIO_GRANTED','GATE')
            for w,k,v in [(A,1,100),(B,2,1)]]
        b.commit(votes,p.end);result=b.evaluate(p.end+1)
        self.assertEqual(result.option_weights,(D(30),D(1)))
    def test_ve_future_lock_events_not_backdated(self):
        s=next(x for x in ve_specs() if x['id']=='EXTEND_AFTER_SNAPSHOT')
        ledger,f,p,r,votes=build_ve_case(s)
        b=CommonBox(p,r,'SCENARIO_ASSUMED',VoteEscrowWeightPolicy(f),allow_assumed_rights=True)
        b.commit(votes,p.end)
        self.assertEqual(b.evaluate(p.end+1).option_weights,(D(25),D(60)))
    def test_repeated_mechanisms_same_process(self):
        p,r=synthetic_proposal('GATE',G)
        outcomes=[]
        for _ in range(25):
            b=CommonBox(p,r,'SCENARIO_ASSUMED',WalletSqrtNumericV2(),allow_assumed_rights=True)
            votes=[Ballot(p.id,w,k,D(v),(D(v),),p.start+1,str(k),'1',42,'SCENARIO_ASSUMED','SCENARIO_GRANTED','GATE')
                for w,k,v in [(A,1,9),(B,2,4)]]
            b.commit(votes,p.end);outcomes.append(b.evaluate(p.end+1).outcome)
        self.assertEqual(set(outcomes),{'ACCEPTED'})
    def test_future_ballot_forbidden(self):
        p,r=synthetic_proposal('GATE',G)
        b=CommonBox(p,r,'SCENARIO_ASSUMED',WalletSqrtNumericV2(),allow_assumed_rights=True)
        v=Ballot(p.id,A,1,D(1),(D(1),),p.start+1,'v','1',42,'SCENARIO_ASSUMED','SCENARIO_GRANTED','GATE')
        with self.assertRaises(InputError):b.commit([v],p.start)

if __name__=='__main__':unittest.main()
