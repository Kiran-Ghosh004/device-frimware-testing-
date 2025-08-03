import pytest
from source.device import SimulatedDevice

@pytest.fixture
def device():
    d = SimulatedDevice()
    d.power_on()
    return d

def test_power_on(device):
    assert device.powered_on is True
    assert device.status == "READY"

def test_write_and_read(device):
    device.write("0x01", "data1")
    assert device.read("0x01") == "data1"

def test_invalid_write(device):
    with pytest.raises(ValueError):
        device.write("01", 123)

def test_read_unwritten_address(device):
    assert device.read("0x99") is None

def test_write_in_wrong_state():
    d = SimulatedDevice()  # Not powered on
    with pytest.raises(Exception) as exc_info:
        d.write("0x01", "data")
    assert str(exc_info.value) == "Device not ready"

def test_reset_function(device):
    device.write("0x01", "data")
    device.reset()
    assert device.read("0x01") is None
    assert device.status == "READY"

def test_firmware_upgrade(device):
    device.upgrade_firmware("2.0.0")
    assert device.firmware_version == "2.0.0"
    assert device.status == "READY"
    assert device.memory == {}

def test_memory_failure_injection():
    d = SimulatedDevice()
    d.power_on()
    d.inject_memory_failure()
    assert d.status == "ERROR"
    with pytest.raises(Exception) as exc_info:
        d.write("0x01", "data")
    assert str(exc_info.value) == "Device not ready" # memory is None