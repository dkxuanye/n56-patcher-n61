"""Extract J96/N66 19H422 and native N56/N61 16H88 inputs."""
from pathlib import Path

from core.native_device import native_device
from patches.n56.shared.impl.inputs import OUTPUTS, generate as generate_inputs, inputs_ready


def generate(n56, n66, j96, out, model="N56"):
    return generate_inputs(n56, n66, j96, out, build="19H422", model=model)


def generate_for(ctx):
    return generate(ctx.ipsw_input(ctx.native), ctx.ipsw_input("n66"),
                    ctx.ipsw_input("j96"), out=Path(ctx.derived_root),
                    model=native_device(ctx).model)
