"""DataDoubleSlit - quantum-inspired interference simulation for structured data.

This module models how two parallel interpretations of the same input may
interfere constructively or destructively before a decision is made. It is
useful for educational demos, prompt analysis, and multi-agent experiments
that need a lightweight, inspectable interference metaphor.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import List, Optional, Union

import numpy as np

try:
    import matplotlib.pyplot as plt  # type: ignore
except ImportError:  # pragma: no cover
    plt = None


InputData = Union[str, List[float], np.ndarray]


@dataclass
class DoubleSlitResult:
    """Container for the results of a double-slit simulation."""

    pattern: np.ndarray
    interference_score: float
    collapse_positions: Optional[List[float]] = None
    visualization_path: Optional[str] = None


class DataDoubleSlit:
    """Simulator for data-driven double-slit interference."""

    def __init__(self, screen_size: int = 400, wavelength: float = 1.0) -> None:
        self.screen_size = screen_size
        self.wavelength = wavelength

    def _stable_text_parameters(self, data: str) -> tuple[float, float]:
        """Map text to deterministic waveform parameters using SHA-256."""
        digest = hashlib.sha256(data.encode("utf-8")).digest()
        freq_seed = int.from_bytes(digest[:8], "big")
        phase_seed = int.from_bytes(digest[8:16], "big")

        frequency = 0.25 + (freq_seed / (2**64 - 1)) * 2.75
        phase = (phase_seed / (2**64 - 1)) * 2.0 * np.pi
        return frequency, phase

    def _to_amplitude(self, data: InputData) -> np.ndarray:
        """Convert arbitrary data into a continuous amplitude signal."""
        if isinstance(data, str):
            x = np.linspace(-10.0, 10.0, self.screen_size)
            frequency, phase = self._stable_text_parameters(data)
            amplitude = np.sin((x / self.wavelength) * frequency + phase)
            return amplitude

        arr = np.array(data, dtype=float)
        if arr.size < self.screen_size:
            arr = np.pad(arr, (0, self.screen_size - arr.size), mode="constant")
        return arr[: self.screen_size]

    @staticmethod
    def _normalized_interference_score(
        double_intensity: np.ndarray,
        single_intensity: np.ndarray,
    ) -> float:
        """Return a score in the [0, 1] range based on constructive gain."""
        max_single = float(np.max(single_intensity))
        max_double = float(np.max(double_intensity))
        if max_single <= 0.0 and max_double <= 0.0:
            return 0.0

        constructive_gain = max(max_double - max_single, 0.0)
        denominator = max(max_double, 1e-8)
        return float(np.clip(constructive_gain / denominator, 0.0, 1.0))

    def run(
        self,
        data: InputData,
        slit_separation: float = 2.0,
        observe: bool = False,
        plot: bool = False,
    ) -> DoubleSlitResult:
        """Simulate a data-driven double-slit experiment."""
        amplitude = self._to_amplitude(data)

        x = np.linspace(-10.0, 10.0, self.screen_size)
        half_sep = slit_separation / 2.0

        slit1 = np.exp(-((x + half_sep) ** 2) / 2.0)
        slit2 = np.exp(-((x - half_sep) ** 2) / 2.0)

        interference_field = slit1 * amplitude + slit2 * amplitude
        intensity = np.abs(interference_field) ** 2

        single_field = slit1 * amplitude
        single_intensity = np.abs(single_field) ** 2

        interference_score = self._normalized_interference_score(intensity, single_intensity)

        collapse_positions: Optional[List[float]] = None
        if observe:
            total_intensity = float(np.sum(intensity))
            if total_intensity <= 0.0 or not np.isfinite(total_intensity):
                probabilities = np.full(self.screen_size, 1.0 / self.screen_size)
            else:
                probabilities = intensity / total_intensity
            collapse_positions = np.random.choice(x, size=1000, p=probabilities).tolist()

        visualization_path: Optional[str] = None
        if plot and plt is not None:
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.plot(x, intensity, label="Double Slit (Interference)", color="blue")
            ax.plot(
                x,
                single_intensity,
                linestyle="--",
                label="Single Slit (Reference)",
                color="red",
            )
            ax.set_title("DataDoubleSlit - Interference Pattern")
            ax.set_xlabel("Screen position")
            ax.set_ylabel("Intensity / Probability")
            ax.legend()
            fig.tight_layout()
            visualization_path = "datadoubleslit_result.png"
            fig.savefig(visualization_path)
            plt.close(fig)

        return DoubleSlitResult(
            pattern=intensity,
            interference_score=interference_score,
            collapse_positions=collapse_positions,
            visualization_path=visualization_path,
        )


__all__ = ["DataDoubleSlit", "DoubleSlitResult"]
