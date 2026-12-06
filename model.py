"""
Modul 1: Struktur Data Transaksi Memori & Hasil Simulasi
Penanggung Jawab: Muhammad Salmani
"""

from dataclasses import dataclass
from typing import List

@dataclass
class MemoryRequest:
    req_id: int
    source_unit: str       # "CPU_Grace" atau "GPU_Blackwell"
    is_remote_domain: bool # True jika mengakses domain memori jauh (pada mode NUMA)
    cache_hit: bool        # True jika hit di L3/LLC
    arrival_time_ns: float = 0.0
    completion_time_ns: float = 0.0

    @property
    def latency_ns(self) -> float:
        return self.completion_time_ns - self.arrival_time_ns

@dataclass
class SimulationResult:
    architecture_mode: str
    remote_ratio: float
    avg_latency_ns: float
    p95_latency_ns: float
    throughput_mops: float
    total_requests: int
