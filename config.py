"""
Modul 1: Konfigurasi dan Parameter Arsitektur NVIDIA Grace (GB10)
Penanggung Jawab: Muhammad Salmani
Sumber Parameter:
- NVIDIA Grace CPU Superchip Architecture Whitepaper
- NVIDIA GB10 Technical Brief (LPDDR5X Unified Memory & NVLink-C2C)
"""

from dataclasses import dataclass

@dataclass
class GraceSoCConfig:
    soc_name: str = "NVIDIA Grace Blackwell GB10 (DGX Spark)"
    isa: str = "ARMv9.2-A (RISC)"
    total_cores: int = 20  # 10 Cortex-X925 + 10 Cortex-A725
    memory_type: str = "128 GB LPDDR5X Unified Memory"
    bus_width_bits: int = 256
    
    # Parameter Latensi Dasar (dalam nanodetik / ns)
    l1_hit_latency_ns: float = 1.2
    l2_hit_latency_ns: float = 4.5
    l3_hit_latency_ns: float = 12.0
    
    # Unified Memory (NVLink-C2C Coherent Access)
    unified_local_latency_ns: float = 65.0
    nvlink_c2c_snoop_overhead_ns: float = 8.0  # Overhead koherensi cache C2C
    
    # Pembanding (Baseline): Arsitektur NUMA 2-Domain
    numa_local_latency_ns: float = 65.0
    numa_remote_penalty_ns: float = 48.0  # Penalti akses lintas-domain (cross-socket hop)
    
    # Parameter Antrean & Bandwidth Simulasi
    memory_controllers: int = 8
    service_time_per_req_ns: float = 2.5
    num_requests: int = 5000
    random_seed: int = 42
