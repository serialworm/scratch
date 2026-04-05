def tower_of_hanoi(n, source, destination, auxiliary, moves):
    """
    Solve the Tower of Hanoi puzzle recursively.
    Rules:
    1. Only one disk can be moved at a time.
    2. No larger disk can be placed on top of a smaller disk.
    
    n: Number of disks
    source: Starting peg
    destination: Target peg
    auxiliary: Temporary peg
    moves: List to store the steps taken
    """
    if n == 1:
        moves.append(f"Move disk 1 from {source} to {destination}")
        return

    # 1. Move (n-1) disks from source to auxiliary using destination as buffer
    tower_of_hanoi(n - 1, source, auxiliary, destination, moves)
    
    # 2. Move the nth disk from source to destination
    moves.append(f"Move disk {n} from {source} to {destination}")
    
    # 3. Move (n-1) disks from auxiliary to destination using source as buffer
    tower_of_hanoi(n - 1, auxiliary, destination, source, moves)

if __name__ == "__main__":
    n = 3
    moves = []
    tower_of_hanoi(n, 'A', 'C', 'B', moves)
    print(f"Tower of Hanoi moves for {n} disks:")
    for move in moves:
        print(move)
