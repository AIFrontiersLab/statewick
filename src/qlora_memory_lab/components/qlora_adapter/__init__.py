"""QLoRA Adapter.

Implements the winning architecture using 4-bit NormalFloat (NF4) quantization and Double Quantization.
"""

from qlora_memory_lab.components.qlora_adapter.adapter import ROLE, build
from qlora_memory_lab.components.qlora_adapter.config import CONFIG, QloraAdapterConfig
from qlora_memory_lab.components.qlora_adapter.errors import QloraAdapterError
from qlora_memory_lab.components.qlora_adapter.service import QloraAdapterService

__all__ = ["CONFIG", "ROLE", "build", "QloraAdapterConfig", "QloraAdapterError", "QloraAdapterService"]
