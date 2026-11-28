import pytest
import game.racer as mod

CASES = [
    ("rac_fixed_tick_interp", (1,)),
    ("rac_collision_fx_rollback", (1,)),
    ("rac_checkpoint_idempotent", (1,)),
    ("rac_ghost_full_state", (1,)),
    ("rac_start_clock_align", (1,)),
    ("rac_lap_authoritative_recompute", (1,)),
    ("rac_input_buffer_resample", (1,)),
    ("load_racer", (1,)),
    ("step_racer", (1,)),
    ("present_racer", (1,)),
    ("validate_racer", (1,)),
    ("metrics_racer", (1,)),
    ("audit_racer", (1,)),
    ("fallback_racer", (1,)),
    ("determinism_racer", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
