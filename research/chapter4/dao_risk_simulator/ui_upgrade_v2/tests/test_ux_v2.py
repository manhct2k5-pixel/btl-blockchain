"""Behavioral acceptance checks for the revised interface, independent of visual style."""
from pathlib import Path
import sys
import pytest
from streamlit.testing.v1 import AppTest
ROOT=Path(__file__).resolve().parents[1]
APP=ROOT.parent
sys.path.insert(0,str(APP))
import service as svc
sys.path.insert(0,str(ROOT))
from verify_upgrade import protect,read,sha,WS

def start():return AppTest.from_file(str(APP/'app.py'),default_timeout=40).run()
def nav(at,i):return at.radio(key='page').set_value(at.radio(key='page').options[i]).run()
def good(at):assert not at.exception and not at.error

def test_ui_revision_keeps_model_service_and_frozen_research():
    m=read(ROOT/'IMMUTABLE_RESEARCH_FILES.json')
    for rel in ('chapter4/dao_risk_simulator/service.py','chapter4/dao_risk_simulator/provenance.py',
        'chapter4/experiments/sensitivity_analysis_audit_v2/information_v2.py'):
        assert sha(WS/rel)==m[rel]
    assert protect()==len(m)

def test_launchpad_has_real_actions_without_running_model():
    at=start();good(at)
    assert len(at.button)>=2
    assert 'last_bundle' not in at.session_state
    assert 'current_request' not in at.session_state or at.session_state['current_request'].get('grant') is None

@pytest.mark.parametrize('key',['quick_config','quick_demo'])
def test_quickstart_navigates_and_requires_consent(key):
    at=start();at.button(key=key).click().run();good(at)
    assert at.radio(key='page').value==at.radio(key='page').options[2]
    assert at.session_state['current_request']['grant'] is None
    assert 'last_bundle' not in at.session_state

def test_config_has_reset_and_explicit_ungranted_default():
    at=nav(start(),2);good(at)
    assert at.button(key='reset_template')
    assert at.session_state['current_request']['grant'] is None
    assert at.session_state['current_request']['config']['attack']['family']=='SPLIT'

def test_reset_restores_valid_template_after_bad_input():
    at=nav(start(),2);at.text_input(key='cap_SPLIT').set_value('-1').run()
    assert at.error
    at.button(key='reset_template').click().run();good(at)
    assert at.text_input(key='cap_SPLIT').value=='100000'
    assert at.session_state['current_request']['grant'] is None
    assert 'last_bundle' not in at.session_state

def test_revised_result_still_calls_exact_model():
    at=nav(start(),2);at.checkbox(key='cfg_grant').check().run()
    at.button(key='run_single').click().run();good(at)
    b=at.session_state['last_bundle'];direct=svc.run_scenario(b['request'],['TW'])
    assert b['results']==direct['results']
    assert len(at.metric)>=2

def test_ve_switch_does_not_keep_split_grant_controls():
    at=nav(start(),2);at.selectbox(key='cfg_template').set_value('VE_MOBILIZE').run();good(at)
    assert not any(x.key=='cfg_grant' for x in at.checkbox)
    assert at.session_state['current_request']['config']['mechanism']=='VE'
    at.button(key='run_single').click().run();good(at)
    assert at.session_state['last_bundle']['results'][0]['mechanism']=='VE'

@pytest.mark.parametrize('key',['quick_config','quick_demo'])
def test_quickstart_navigates_and_requires_consent(key):
    at=start();at.button(key=key).click().run();good(at)
    assert at.radio(key='page').value==at.radio(key='page').options[2]
    assert at.session_state['current_request']['grant'] is None
    assert 'last_bundle' not in at.session_state

def test_unknown_rate_remains_human_readable_not_zero():
    at=nav(start(),2);at.button(key='run_single').click().run();good(at)
    b=at.session_state['last_bundle']
    assert b['results'][0]['state']=='NOT_READY'
    assert b['summary'][0]['rate_eligible'] is None
    visible=[str(x.value) for x in at.metric]+[str(x.value) for x in at.markdown]+[x.value.to_string() for x in at.dataframe]
    assert any('Không xác định' in value for value in visible)
