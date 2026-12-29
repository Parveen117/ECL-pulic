"""Opt-in exact ordered-history gate over the existing ECL closure certificate."""
from .closure_engine import certify, canonical_json_hash, ClosureSample, ComplexPoint

SCHEMA="ecl-history-closure/1"

def normalize(word,b):
    if type(word) is not list or len(word)>1024 or any(type(i) is not int or i==0 or abs(i)>b for i in word):
        raise ValueError("invalid bounded generator tape")
    stack=[]
    for x in word:
        if stack and stack[-1]==-x: stack.pop()
        else: stack.append(x)
    return stack

def certify_history(samples, *, signs, expected, observed, target, thresholds=None):
    """Expected tape and target belong to the trusted contract, not the proposer."""
    if type(signs) is not list or not 1<=len(signs)<=16 or any(type(i) is not int or abs(i)!=1 for i in signs):
        raise ValueError("invalid sign catalogue")
    if target not in ("literal","reduced"):
        raise ValueError("explicit history target required")
    exp=normalize(expected,len(signs))
    obs=None if observed is None else normalize(observed,len(signs))
    base=certify(samples,thresholds).as_dict()
    if obs is None:
        history_status="MISSING_HISTORY"
    else:
        history_status="MATCH" if (obs==exp if target=="reduced" else observed==expected) else "ORDER_MISMATCH"
    # Noncompensatory composition. A history match cannot override old HOLD/REJECT.
    if base["classification"]=="REJECT" or history_status=="ORDER_MISMATCH":
        decision="REJECT"
    elif base["classification"]=="HOLD" or history_status=="MISSING_HISTORY":
        decision="HOLD"
    else:
        decision="COMMIT"
    payload={"schema":SCHEMA,"target":target,"signs":signs,"expected":expected,"observed":observed,
             "expected_reduced":exp,"observed_reduced":obs,"base_certificate":base,
             "history_status":history_status,"classification":decision,
             "closure_before_commit":decision=="COMMIT"}
    return {**payload,"certificate_hash":canonical_json_hash(payload)}

def replay(samples,certificate,*,signs,expected,observed,target,thresholds=None):
    actual=certify_history(samples,signs=signs,expected=expected,observed=observed,target=target,thresholds=thresholds)
    if actual!=certificate: raise ValueError("history certificate mismatch")
    return actual

def demo():
    # The detector sees the constant response, phase and common alternating
    # orientation of these two distinct length-four commutators.
    samples=[ClosureSample(i,ComplexPoint(1,0),ComplexPoint(1,0),0,0,(-1)**i,(-1)**i)
             for i in range(5)]
    w=[1,2,-1,-2]; inv=[2,1,-2,-1]
    def one(observed,target):
        return certify_history(samples,signs=[-1,-1],expected=w,observed=observed,target=target)
    return [one(w,"literal"),one(inv,"reduced"),one(None,"reduced"),
            one(w+[1,-1],"reduced"),one(w+[1,-1],"literal")]

if __name__=="__main__":
    import json
    print(json.dumps(demo(),indent=2,sort_keys=True))
