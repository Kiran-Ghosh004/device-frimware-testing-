class SimulatedDevice:
    def __init__(self):
        self.powered_on = False
        self.status = "OFF"
        self.memory = {}
        self.firmware_version = "1.0.0"
        self.boot_count = 0
        self.log = []

    def power_on(self):
        self.powered_on = True
        self.status = "BOOTING"
        self.boot_count += 1
        self._boot()
        self._log_event("Power On")

    def _boot(self):
        # Simulate boot time delay or checks
        self.status = "READY"
        self._log_event("Boot Complete")

    def power_off(self):
        self.powered_on = False
        self.status = "OFF"
        self._log_event("Power Off")

    def write(self, address, data):
        if self.status != "READY":
            raise Exception("Device not ready")
        if address.startswith("0x") and isinstance(data, str):
            self.memory[address] = data
            self._log_event(f"Write to {address}: {data}")
        else:
            raise ValueError("Invalid address or data type")

    def read(self, address):
        if self.status != "READY":
            raise Exception("Device not ready")
        result = self.memory.get(address, None)
        self._log_event(f"Read from {address}: {result}")
        return result

    def reset(self):
        self.memory = {}
        self.status = "READY"
        self._log_event("Device Reset")

    def upgrade_firmware(self, new_version):
        if not isinstance(new_version, str):
            raise ValueError("Invalid firmware version")
        self.firmware_version = new_version
        self.reset()
        self._log_event(f"Firmware upgraded to {new_version}")

    def inject_memory_failure(self):
        self.memory = None  # simulate failure
        self.status = "ERROR"
        self._log_event("Memory Failure Injected")

    def _log_event(self, event):
        from datetime import datetime
        self.log.append({"timestamp": datetime.now().isoformat(), "event": event})