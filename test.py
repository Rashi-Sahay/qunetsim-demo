from qunetsim.components import Host, Network
from qunetsim.objects import Logger
import time

Logger.DISABLED = False

def main():
    network = Network.get_instance()
    network.start()

    alice = Host('Alice')
    bob = Host('Bob')

    alice.add_connection(bob.host_id)
    bob.add_connection(alice.host_id)

    alice.start()
    bob.start()
    network.add_hosts([alice, bob])

    # Step 1: Create and share EPR
    alice.send_epr(bob.host_id, await_ack=True)
    q_alice = alice.get_epr(bob.host_id, wait=5)
    q_bob = bob.get_epr(alice.host_id, wait=5)

    # Step 2: Measure
    alice_bit = q_alice.measure()
    bob_bit = q_bob.measure()

    print(f"Measurements:\n Alice measured: {alice_bit}\n Bob measured: {bob_bit}")

    # Step 3: Alice sends her result as classical message
    alice.send_classical(bob.host_id, str(alice_bit))
    print("Alice sent her measurement result to Bob.")

    # Step 4: Bob receives the classical message
    msg = bob.get_classical(alice.host_id, wait=5)
    print(f"Bob received Alice's measurement result: {msg}")

    # Allow time before stopping network
    time.sleep(1)
    network.stop(True)


if __name__ == "__main__":   # <-- this is REQUIRED on Windows
    main()
