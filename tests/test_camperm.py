import pytest
import mobile.camperm as mod

CASES = [
    ("cmp_deny_guide", (1,)),
    ("cmp_foreground_refresh", (1,)),
    ("cmp_album_channel", (1,)),
    ("cmp_settings_jump", (1,)),
    ("cmp_init_after_grant", (1,)),
    ("cmp_real_reason", (1,)),
    ("load_camperm", (1,)),
    ("build_camperm", (1,)),
    ("render_camperm", (1,)),
    ("validate_camperm", (1,)),
    ("metrics_camperm", (1,)),
    ("audit_camperm", (1,)),
    ("fallback_camperm", (1,)),
    ("determinism_camperm", (1,)),
    ("replay_camperm", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
