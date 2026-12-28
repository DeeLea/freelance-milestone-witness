import json, sys, types
# Minimal GenLayer stub so the contract module can be imported/compiled in CI
# without a GenVM runtime. On-chain it uses the real v0.4 py-genlayer runner.
gl = types.ModuleType('genlayer')
class Contract: pass
gl.contract = types.SimpleNamespace(Contract=Contract)
def _deco(fn): return fn
gl.public = types.SimpleNamespace(write=_deco, view=_deco)
gl.message = types.SimpleNamespace(sender_address='0x1111111111111111111111111111111111111111')
gl.nondet = types.SimpleNamespace()
gl.eq_principle = types.SimpleNamespace(); gl.u32 = int
sys.modules['genlayer'] = gl
import freelance_milestone_witness as m

def test_criteria():
    assert m.parse_criteria('Ship the landing page;;Include pricing section') == ['Ship the landing page', 'Include pricing section']
    try:
        m.parse_criteria('only one criterion here')
        assert False
    except ValueError:
        pass

def test_verdicts():
    assert m.verdict_from_statuses(['PASS', 'PASS'], False) == 'ACCEPTED'
    assert m.verdict_from_statuses(['PASS', 'FAIL'], False) == 'REVISION_NEEDED'
    assert m.verdict_from_statuses(['PASS', 'UNCLEAR'], False) == 'NEEDS_EVIDENCE'
    assert m.verdict_from_statuses(['PASS'], True) == 'OUT_OF_SCOPE'

def test_validate_review():
    raw = json.dumps({'criteria': [{'index': 2, 'status': 'FAIL', 'evidence': 'no pricing'}, {'index': 1, 'status': 'PASS', 'evidence': 'page live'}], 'out_of_scope': False, 'summary': 'revise'})
    out = m.validate_review(raw, 2)
    assert [r['index'] for r in out['criteria']] == [1, 2]
    try:
        m.validate_review(json.dumps({'criteria': [{'index': 1, 'status': 'PASS', 'evidence': 'x'}]}), 2)
        assert False
    except ValueError:
        pass

def test_lifecycle_guards():
    c = m.FreelanceMilestoneWitness('MS-1', 'https://example.com/brief', '0x2222222222222222222222222222222222222222', 'Ship the landing page;;Include pricing section', 3)
    assert c.status == 'OPEN' and c.criteria_count == 2
    # client cannot submit as freelancer
    try:
        c.submit_deliverable('https://example.com/work', 'done')
        assert False
    except ValueError:
        pass
    gl.message.sender_address = '0x2222222222222222222222222222222222222222'
    c.submit_deliverable('https://example.com/work', 'done')
    assert c.status == 'SUBMITTED' and c.round == 1
    state = json.loads(c.get_state())
    assert state['status'] == 'SUBMITTED'
