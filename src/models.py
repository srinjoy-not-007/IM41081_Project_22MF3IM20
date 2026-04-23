from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class GreenfieldProject:
    material_cost: float
    labor_cost: float
    carbon_tonnes: float
    delay_cost: float = 0.0

    def carbon_cost(self, carbon_price: float) -> float:
        return self.carbon_tonnes * carbon_price

    def total_cost(self, carbon_price: float) -> float:
        return self.material_cost + self.labor_cost + self.delay_cost + self.carbon_cost(carbon_price)

    def to_dict(self, carbon_price: float) -> Dict[str, float]:
        data = asdict(self)
        data["carbon_cost"] = self.carbon_cost(carbon_price)
        data["total_cost"] = self.total_cost(carbon_price)
        data["option"] = "greenfield"
        return data


@dataclass
class AdaptiveReuseProject:
    material_cost: float
    labor_cost: float
    disassembly_cost: float
    salvage_value: float
    carbon_tonnes: float
    delay_cost: float = 0.0

    def carbon_cost(self, carbon_price: float) -> float:
        return self.carbon_tonnes * carbon_price

    def total_cost(self, carbon_price: float) -> float:
        return (
            self.material_cost
            + self.labor_cost
            + self.disassembly_cost
            + self.delay_cost
            - self.salvage_value
            + self.carbon_cost(carbon_price)
        )

    def to_dict(self, carbon_price: float) -> Dict[str, float]:
        data = asdict(self)
        data["carbon_cost"] = self.carbon_cost(carbon_price)
        data["total_cost"] = self.total_cost(carbon_price)
        data["option"] = "adaptive_reuse"
        return data
