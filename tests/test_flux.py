"""Regression tests for the downstream flux on uniformly spaced grids."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from calculations import solve_constant_diffusivity_model


class FluxTests(unittest.TestCase):
    def test_same_grid_gives_same_flux(self):
        # Both requested spacings produce four intervals over a unit length.
        params = {"diffusion_coeff": 1.0, "C_eq": 1.0, "L": 1.0, "T": 1.0, "dt": 0.05}
        profile, flux, _, _ = solve_constant_diffusivity_model(**params, dx=0.25)
        other_profile, other_flux, _, table = solve_constant_diffusivity_model(
            **params, dx=0.24
        )

        np.testing.assert_allclose(other_profile, profile)
        np.testing.assert_allclose(other_flux, flux)
        np.testing.assert_allclose(table["Flux"], flux)

    def test_steady_state_flux_for_rounded_grid(self):
        # At steady state the concentration is linear and J = D * C_eq / L.
        _, flux, _, _ = solve_constant_diffusivity_model(
            diffusion_coeff=1.0, C_eq=1.0, L=1.0, T=5.0, dt=0.1, dx=0.3
        )
        np.testing.assert_allclose(flux[-1], 1.0, rtol=1e-4)
