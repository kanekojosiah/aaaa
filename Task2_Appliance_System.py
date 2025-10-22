"""
Task2_Appliance_System.py
Task 2 - Create Your Own OOP System (Inheritance & Method Overriding)
Example theme: Appliances (parent class Appliance; child classes WashingMachine, Microwave, Refrigerator)
Run: python Task2_Appliance_System.py
"""

from typing import List

class Appliance:
    """
    Parent class for home appliances.
    - Attributes: name (model), power_watts, is_on
    - Methods: turn_on, turn_off, status, operate (default behavior)
    """
    def __init__(self, name: str, power_watts: int):
        if not name:
            raise ValueError("Appliance name must be provided.")
        if not isinstance(power_watts, int) or power_watts <= 0:
            raise ValueError("power_watts must be a positive integer.")
        self.name = name
        self.power_watts = power_watts
        self.is_on = False

    def turn_on(self):
        """Generic turn_on: sets is_on True and prints a message."""
        self.is_on = True
        print(f"[Appliance] {self.name} is now ON (consuming {self.power_watts}W).")

    def turn_off(self):
        """Generic turn_off: sets is_on False and prints a message."""
        self.is_on = False
        print(f"[Appliance] {self.name} is now OFF.")

    def status(self):
        """Print current status succinctly."""
        state = "ON" if self.is_on else "OFF"
        print(f"[Status] {self.name}: {state}")

    def operate(self):
        """
        Generic operate method: does nothing specific.
        Subclasses should override this to implement appliance-specific behavior.
        """
        if not self.is_on:
            print(f"[Operate] {self.name} is OFF — cannot operate.")
        else:
            print(f"[Operate] {self.name} is running a generic operation.")

# --- Subclasses ---

class WashingMachine(Appliance):
    """
    WashingMachine overrides turn_on to spin up, and provides start_wash for cycles.
    """
    def __init__(self, name: str, power_watts: int, capacity_kg: float):
        super().__init__(name, power_watts)
        self.capacity_kg = capacity_kg
        self.current_cycle = None

    def turn_on(self):
        # use super to set is_on and then add specific behavior
        super().turn_on()
        print(f"[WashingMachine] {self.name} performs a quick drum self-check. Capacity: {self.capacity_kg}kg.")

    def start_wash(self, cycle: str):
        if not self.is_on:
            print(f"[WashingMachine] {self.name} is OFF — please turn it on before starting a cycle.")
            return
        self.current_cycle = cycle
        print(f"[WashingMachine] {self.name} started '{cycle}' cycle. Filling water and agitating...")

    def operate(self):
        # override operate to run wash-related behavior
        if not self.is_on:
            print(f"[WashingMachine] {self.name} is OFF — cannot operate.")
        elif self.current_cycle is None:
            print(f"[WashingMachine] {self.name} is ON but no cycle selected. Use start_wash().")
        else:
            print(f"[WashingMachine] {self.name} is running the '{self.current_cycle}' cycle. Spinning...")

class Microwave(Appliance):
    """
    Microwave overrides turn_on to warm up magnetron and provides set_timer for countdown.
    """
    def __init__(self, name: str, power_watts: int, has_grill: bool = False):
        super().__init__(name, power_watts)
        self.has_grill = has_grill
        self.timer_seconds = 0

    def turn_on(self):
        # override but still call parent turn_on
        super().turn_on()
        print(f"[Microwave] {self.name} heating cavity. Grill feature: {'Yes' if self.has_grill else 'No'}")

    def set_timer(self, seconds: int):
        if seconds <= 0:
            print(f"[Microwave] {self.name}: timer must be positive.")
            return
        self.timer_seconds = seconds
        print(f"[Microwave] {self.name} timer set to {self.timer_seconds} seconds. Ready to cook.")

    def operate(self):
        if not self.is_on:
            print(f"[Microwave] {self.name} is OFF — cannot operate.")
        elif self.timer_seconds <= 0:
            print(f"[Microwave] {self.name} is ON but timer not set. Use set_timer().")
        else:
            print(f"[Microwave] {self.name} is cooking for {self.timer_seconds} seconds... (beep beep)")
            # simulate finishing
            self.timer_seconds = 0
            print(f"[Microwave] {self.name} finished cooking. Timer reset.")

class Refrigerator(Appliance):
    """
    Refrigerator overrides turn_on to initialize compressor and provides set_temperature.
    The Refrigerator's operate method maintains temperature (different semantics).
    """
    def __init__(self, name: str, power_watts: int, temperature_c: float = 4.0):
        super().__init__(name, power_watts)
        self.temperature_c = temperature_c

    def turn_on(self):
        super().turn_on()
        print(f"[Refrigerator] {self.name} compressor spinning up. Target temp: {self.temperature_c}°C")

    def set_temperature(self, temperature_c: float):
        if temperature_c < -30 or temperature_c > 20:
            print(f"[Refrigerator] {self.name}: temperature out of realistic range.")
            return
        self.temperature_c = temperature_c
        print(f"[Refrigerator] {self.name} temperature set to {self.temperature_c}°C.")

    def operate(self):
        # operate for refrigerator keeps running; show different behavior
        if not self.is_on:
            print(f"[Refrigerator] {self.name} is OFF — cannot maintain temperature.")
        else:
            print(f"[Refrigerator] {self.name} is maintaining {self.temperature_c}°C. Compressor cycles as needed.")

# --- Demo to show polymorphism ---
def demo():
    print("=== Task 2 Demo: Appliances with Inheritance & Method Overriding ===\n")
    appliances: List[Appliance] = [
        WashingMachine("WashPro 3000", 2000, capacity_kg=7.5),
        Microwave("HeatWave X", 1200, has_grill=True),
        Refrigerator("CoolFreezer 1D", 150, temperature_c=3.5)
    ]

    # Turn all appliances on (polymorphism: same method call, different outputs)
    print("Turning all appliances ON (polymorphic turn_on calls):\n")
    for app in appliances:
        app.turn_on()
        print()

    # Use subclass-specific setup
    print("Configuring each appliance with subclass-specific actions:\n")
    # WashingMachine: start a wash cycle
    for app in appliances:
        if isinstance(app, WashingMachine):
            app.start_wash("Quick Wash")
        if isinstance(app, Microwave):
            app.set_timer(90)  # seconds
        if isinstance(app, Refrigerator):
            app.set_temperature(2.0)
    print()

    # Demonstrate polymorphic operate
    print("Operating all appliances (polymorphic operate calls):\n")
    for app in appliances:
        app.operate()
        print()

    # Show statuses
    print("Final statuses:\n")
    for app in appliances:
        app.status()
    print("\n=== End of Demo ===")

if __name__ == '__main__':
    demo()
