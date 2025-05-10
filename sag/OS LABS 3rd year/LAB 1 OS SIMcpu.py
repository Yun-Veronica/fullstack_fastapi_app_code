class HypotheticalCPU:
    def __init__(self):
        self.memory = [0] * 0x1000  # Memory with 4096 (0x1000) 16-bit locations
        self.registers = {
            "PC": 0x000,  # Program Counter
            "AC": 0x0000,  # Accumulator
            "IR": 0x0000,  # Instruction Register
            "I/OAR": 0x000,  # I/O Address Register
            "I/OBR": 0x0000,  # I/O Buffer Register
        }
        self.device = {2: 0x0003, 6: None}  # Devices with IDs and data

    def load_memory(self, instructions):
        """Load instructions into memory"""
        for address, value in instructions.items():
            self.memory[address] = value

    def fetch(self):
        """Fetch the next instruction"""
        self.registers["IR"] = self.memory[self.registers["PC"]]
        self.registers["PC"] += 1

    def decode_execute(self):
        """Decode and execute the instruction"""
        instruction = self.registers["IR"]
        opcode = (instruction >> 12) & 0xF
        address = instruction & 0xFFF

        if opcode == 0x6:  # Load AC from memory
            self.registers["AC"] = self.memory[address]
        elif opcode == 0x8:  # Add value from device to AC
            self.registers["I/OAR"] = address
            self.registers["I/OBR"] = self.device.get(address, 0)
            self.registers["AC"] += self.registers["I/OBR"]
        elif opcode == 0x2:  # Store AC to device
            self.registers["I/OAR"] = address
            self.device[address] = self.registers["AC"]
        else:
            raise ValueError(f"Unknown opcode: {opcode}")

    def run(self):
        """Run the loaded program until the PC reaches an uninitialized memory location."""
        while self.registers["PC"] < len(self.memory) and self.memory[self.registers["PC"]] != 0:
            self.fetch()
            self.decode_execute()
            self.display_state()

    def display_state(self):
        """Display the current state of the CPU and memory."""
        print("\nRegisters:")
        for reg, val in self.registers.items():
            print(f"  {reg}: 0x{val:04X}")
        print("\nMemory:")
        for i in range(0, 0x10):
            print(f"  0x{i:03X}: 0x{self.memory[i]:04X}")
        print("\nDevices:")
        for dev, val in self.device.items():
            print(f"  Device {dev}: {val}")

# Define the program instructions and data
instructions = {
    0x000: 0x6350,  # Load AC from memory location 0x350 (opcode 6, address 0x350)
    0x001: 0x8202,  # Add contents of device 2 to AC (opcode 8, device ID 2)
    0x002: 0x2606,  # Store AC to device 6 (opcode 2, device ID 6)
    0x350: 0x0008,  # Data at memory location 0x350 (value 8)
}

# Create and run the CPU
cpu = HypotheticalCPU()
cpu.load_memory(instructions)

print("\nInitial State:")
cpu.display_state()

print("\nExecution Steps:")
cpu.run()

print("\nFinal State:")
cpu.display_state()
